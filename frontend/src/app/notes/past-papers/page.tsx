"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import PrintableSet, { type Question } from "@/components/practice/PrintableSet";
import { request } from "@/lib/api";
import { SECTION_COLOURS } from "@/lib/sectionColours";

// PRIVATE, admin-only IB SL past-paper practice sets (backend:
// app/api/routes/past_papers.py — 404 for everyone else). /notes/past-papers
// lists sets by topic and by paper for one course (?course=aa-sl | ai-sl) and
// one paper number (?p=1 | 2); ?topic=N or ?paper=id shows one printable set
// as two PDFs: questions only (each with a dotted answer box, like the exam
// paper) or questions with Logic's model answers. ?unit=N shows a "revision by
// unit" set (a course with a hand-made unit map: AI HL), under subtopic headings.

interface Listing {
  course: { id: string; name: string; short: string };
  courses: { id: string; short: string }[];
  paper_numbers: number[];
  papers: { id: string; label: string; paper: number; count: number; solved: number }[];
  topics: { number: number; title: string; count: number }[];
  units: { number: number; title: string; count: number }[];
  unsolved: number;
}
const TOPIC_COLOURS = ["blue", "green", "orange", "pink", "teal"];
const UNIT_COLOURS = ["blue", "teal", "green", "orange", "pink", "purple", "blue", "teal", "green", "orange"];
const COURSE_SHORT: Record<string, string> = { "aa-sl": "AA SL", "ai-sl": "AI SL", "ai-hl": "AI HL", "ial-p1": "IAL P1" };
// AA SL opens on Paper 2 (its fully solved paper); AI SL opens on Paper 1.
const DEFAULT_PAPER: Record<string, string> = { "aa-sl": "2", "ai-sl": "1", "ai-hl": "1", "ial-p1": "1" };

function Tab({ href, active, children }: { href: string; active: boolean; children: React.ReactNode }) {
  return (
    <Link
      href={href}
      className={`rounded-full border px-4 py-1.5 text-sm font-semibold ${
        active ? "border-notes-magenta bg-notes-magenta text-white" : "border-slate-300 bg-white text-slate-600 hover:bg-slate-50"
      }`}
    >
      {children}
    </Link>
  );
}

function PastPapers() {
  const params = useSearchParams();
  const course = params.get("course") ?? "aa-sl";
  const paperNo = params.get("p") ?? DEFAULT_PAPER[course] ?? "2";
  const topic = params.get("topic");
  const paper = params.get("paper");
  const unit = params.get("unit");
  const [listing, setListing] = useState<Listing | null>(null);
  const [set, setSet] = useState<{ title: string; questions: Question[] } | null>(null);
  const [error, setError] = useState<string | null>(null);

  const base = `/notes/past-papers?course=${encodeURIComponent(course)}&p=${encodeURIComponent(paperNo)}`;
  const api = `course=${encodeURIComponent(course)}&paper_no=${encodeURIComponent(paperNo)}`;

  // The backend decides who may see these (admin account, or open locally);
  // anyone else just gets "not available".
  useEffect(() => {
    setError(null);
    if (topic || paper || unit) {
      setSet(null);
      const q = unit
        ? `unit=${encodeURIComponent(unit)}`
        : topic ? `topic=${encodeURIComponent(topic)}` : `paper=${encodeURIComponent(paper!)}`;
      request<{ title: string; questions: Question[] }>(`/api/past-papers/questions?${q}&${api}`)
        .then(setSet)
        .catch(() => setError("This page isn't available."));
    } else {
      setListing(null);
      request<Listing>(`/api/past-papers?${api}`).then(setListing).catch(() => setError("This page isn't available."));
    }
  }, [topic, paper, unit, api]);

  if (error) return <main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">{error}</main>;

  const short = COURSE_SHORT[course] ?? course;
  const edexcel = course === "ial-p1";
  const board = edexcel ? "Edexcel" : "IB";

  if (!topic && !paper && !unit) {
    if (!listing) return <main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">Loading…</main>;
    return (
      <main className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8">
        <header>
          <Link href="/notes" className="text-sm font-medium text-notes-blue hover:underline">← Back to Study Notes</Link>
          <h1 className="notes-heading mt-2 text-3xl text-notes-ink">
            {edexcel ? "Edexcel IAL Pure Mathematics 1 · Past Papers" : `IB ${listing.course.short} · Past Papers (Paper ${paperNo})`}
          </h1>
          <p className="mt-1 text-sm text-slate-600">
            Private (this computer only). Each set prints with the questions exactly as on the paper and
            Logic&apos;s model answers.
          </p>
          <div className="mt-3 flex flex-wrap gap-2">
            {listing.courses.length > 1 &&
              listing.courses.map((c) => (
                <Tab key={c.id} href={`/notes/past-papers?course=${c.id}&p=${DEFAULT_PAPER[c.id] ?? "2"}`} active={c.id === course}>
                  {c.short}
                </Tab>
              ))}
            {listing.courses.length > 1 && listing.paper_numbers.length > 1 && <span className="mx-1 w-px bg-slate-200" />}
            {listing.paper_numbers.length > 1 &&
              listing.paper_numbers.map((n) => (
                <Tab key={n} href={`/notes/past-papers?course=${course}&p=${n}`} active={String(n) === paperNo}>
                  Paper {n}
                </Tab>
              ))}
          </div>
          {listing.unsolved > 0 && (
            <p className="mt-3 rounded-lg bg-amber-50 px-3 py-2 text-xs text-amber-800">
              {listing.unsolved} questions don&apos;t have model answers yet. They appear in their paper (question
              only) but not in the topic sets.
            </p>
          )}
        </header>
        {listing.units.length > 0 && (
          <section className="flex flex-col gap-2">
            <h2 className="notes-heading text-lg text-notes-ink">Revision by unit</h2>
            <p className="-mt-1 text-xs text-slate-500">
              Past-paper questions sorted into your course units, under each unit&apos;s subtopics. A question
              can appear in more than one unit. Thin units are topped up with matching questions from the
              other course&apos;s papers (labelled, e.g. &quot;AI SL · May 2022 TZ1 Paper 2&quot;).
            </p>
            {listing.units.map((u, i) => {
              const c = SECTION_COLOURS[UNIT_COLOURS[i % UNIT_COLOURS.length]] ?? SECTION_COLOURS.blue;
              return u.count > 0 ? (
                <Link key={u.number} href={`${base}&unit=${u.number}`}
                  className="flex items-center justify-between gap-3 rounded-lg border px-4 py-3 hover:brightness-95"
                  style={{ backgroundColor: c.tint, borderColor: c.line, borderLeft: `6px solid ${c.solid}` }}>
                  <span className="notes-heading text-base" style={{ color: c.ink }}>{u.number} · {u.title}</span>
                  <span className="shrink-0 text-xs font-semibold text-slate-600">{u.count} questions →</span>
                </Link>
              ) : (
                <div key={u.number} className="rounded-lg border border-dashed border-slate-200 px-4 py-3 text-slate-400">
                  {u.number} · {u.title} — no Paper {paperNo} questions
                </div>
              );
            })}
          </section>
        )}
        <section className="flex flex-col gap-2">
          <h2 className="notes-heading text-lg text-notes-ink">By topic</h2>
          {listing.topics.map((t) => {
            const c = SECTION_COLOURS[TOPIC_COLOURS[(t.number - 1) % TOPIC_COLOURS.length]];
            return t.count > 0 ? (
              <Link key={t.number} href={`${base}&topic=${t.number}`}
                className="flex items-center justify-between rounded-lg border px-4 py-3 hover:brightness-95"
                style={{ backgroundColor: c.tint, borderColor: c.line, borderLeft: `6px solid ${c.solid}` }}>
                <span className="notes-heading text-lg" style={{ color: c.ink }}>{t.number} · {t.title}</span>
                <span className="text-xs font-semibold text-slate-600">{t.count} questions →</span>
              </Link>
            ) : (
              <div key={t.number} className="rounded-lg border border-dashed border-slate-200 px-4 py-3 text-slate-400">
                {t.number} · {t.title} — no Paper {paperNo} questions yet
              </div>
            );
          })}
        </section>
        <section className="flex flex-col gap-2">
          <h2 className="notes-heading text-lg text-notes-ink">By paper</h2>
          {listing.papers.map((p) => (
            <Link key={p.id} href={`${base}&paper=${p.id}`}
              className="flex items-center justify-between rounded-lg border border-slate-200 bg-white px-4 py-3 hover:bg-slate-50">
              <span className="notes-heading text-lg text-notes-ink">{p.label}</span>
              <span className="text-xs font-semibold text-slate-600">
                {p.count} questions{p.solved < p.count ? ` · ${p.solved} answered` : ""} →
              </span>
            </Link>
          ))}
        </section>
      </main>
    );
  }

  if (!set) return <main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">Loading…</main>;
  return (
    <PrintableSet
      title={set.title}
      questions={set.questions}
      kicker={edexcel ? "Edexcel IAL Pure Mathematics 1 (WMA11)" : `IB Mathematics ${short} · Paper ${paperNo}`}
      docTitle={edexcel ? `${set.title} – Edexcel IAL P1` : `${set.title} – ${board} ${short} Paper ${paperNo}`}
      // AA SL Paper 1 is the non-calculator paper
      note={course === "aa-sl" && paperNo === "1" ? "no calculator" : edexcel ? "calculator allowed" : "calculator (GDC) allowed"}
      backHref={base}
      backLabel="All past papers"
      // opens on the questions only; "Show model answers" (or ?version=answers) adds them
      initialMode={params.get("version") === "answers" ? "after" : "hidden"}
      questionName={(q) => `Question ${q.n}`}
    />
  );
}

export default function PastPapersPage() {
  return (
    <Suspense fallback={<main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">Loading…</main>}>
      <PastPapers />
    </Suspense>
  );
}
