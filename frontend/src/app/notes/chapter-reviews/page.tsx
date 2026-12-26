"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import PrintableSet, { type Question } from "@/components/practice/PrintableSet";
import { request } from "@/lib/api";
import { SECTION_COLOURS } from "@/lib/sectionColours";

// PRIVATE textbook question sets (backend: app/api/routes/chapter_reviews.py —
// 404 for everyone else): the Edexcel IAL "Chapter review"s and the GCSE
// revision guide's "Revision Questions". /notes/chapter-reviews lists them
// book by book (?book=GCSE keeps one book); ?review=id shows one printable
// set, as the same two PDFs as the past papers.

interface Review {
  id: string;
  book: string;
  book_label: string;
  chapter: number;
  title: string;
  kind: "review" | "revision";
  count: number;
  solved: number;
}
interface QuestionSet {
  title: string;
  questions: Question[];
  compact?: boolean;
}
const BOOK_COLOURS: Record<string, string> = { P1: "blue", S1: "green", GCSE: "purple" };

function ChapterReviews() {
  const params = useSearchParams();
  const review = params.get("review");
  const book = params.get("book");
  const [reviews, setReviews] = useState<Review[] | null>(null);
  const [set, setSet] = useState<QuestionSet | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setError(null);
    if (review) {
      request<QuestionSet>(`/api/chapter-reviews/questions?review=${encodeURIComponent(review)}`)
        .then(setSet)
        .catch(() => setError("This page isn't available."));
    } else {
      setSet(null);
      request<{ reviews: Review[] }>(`/api/chapter-reviews${book ? `?book=${encodeURIComponent(book)}` : ""}`)
        // without ?book= this is the Edexcel IAL page: the GCSE guide has its own
        .then((r) => setReviews(book ? r.reviews : r.reviews.filter((x) => x.book !== "GCSE")))
        .catch(() => setError("This page isn't available."));
    }
  }, [review, book]);

  if (error) return <main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">{error}</main>;

  if (!review) {
    if (!reviews) return <main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">Loading…</main>;
    const books = [...new Set(reviews.map((r) => r.book))];
    const gcse = book === "GCSE";
    return (
      <main className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8">
        <header>
          <Link href="/notes" className="text-sm font-medium text-notes-blue hover:underline">← Back to Study Notes</Link>
          <h1 className="notes-heading mt-2 text-3xl text-notes-ink">
            {gcse ? "GCSE · Revision Questions" : "Edexcel IAL · Chapter Reviews"}
          </h1>
          <p className="mt-1 text-sm text-slate-600">
            Private (this computer only).{" "}
            {gcse
              ? "The revision questions at the end of each section of the GCSE Maths Revision Guide (Higher), exactly as printed, with answer space and Logic's model answers."
              : "The end-of-chapter review from each student book, exactly as printed, with answer space and Logic's model answers."}
          </p>
        </header>
        {books.map((b) => {
          const c = SECTION_COLOURS[BOOK_COLOURS[b] ?? "purple"];
          const items = reviews.filter((r) => r.book === b);
          return (
            <section key={b} className="flex flex-col gap-2">
              <h2 className="notes-heading text-lg" style={{ color: c.ink }}>{items[0].book_label}</h2>
              {items.map((r) => (
                <Link key={r.id} href={`/notes/chapter-reviews?review=${r.id}`}
                  className="flex items-center justify-between gap-3 rounded-lg border px-4 py-3 hover:brightness-95"
                  style={{ backgroundColor: c.tint, borderColor: c.line, borderLeft: `6px solid ${c.solid}` }}>
                  <span className="notes-heading text-lg" style={{ color: c.ink }}>
                    {r.kind === "revision" ? "Section" : "Chapter"} {r.chapter} · {r.title}
                  </span>
                  <span className="shrink-0 text-right text-xs font-semibold text-slate-600">
                    {r.count} questions
                    <span className="block font-normal text-slate-500">
                      {r.solved === r.count ? "model answers ready" : r.solved ? `${r.solved} model answers` : "questions only"}
                    </span>
                  </span>
                </Link>
              ))}
            </section>
          );
        })}
      </main>
    );
  }

  if (!set) return <main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">Loading…</main>;
  const solved = set.questions.some((q) => q.parts.length > 0);
  const gcse = review.startsWith("gcse-");
  return (
    <PrintableSet
      key={review}
      title={set.title}
      questions={set.questions}
      kicker={gcse ? "GCSE Maths (Higher) · Revision questions" : "Edexcel International A Level · Chapter review"}
      docTitle={set.title}
      note={gcse ? "from the GCSE Maths Revision Guide" : "from the Pearson student book"}
      backHref={gcse ? "/notes/chapter-reviews?book=GCSE" : "/notes/chapter-reviews"}
      backLabel={gcse ? "All sections" : "All chapter reviews"}
      initialMode={params.get("version") === "questions" || !solved ? "hidden" : "after"}
      questionName={(q) => (q.label === "Challenge" ? "Challenge" : `Question ${q.label ?? q.n}`)}
      compact={!!set.compact}
    />
  );
}

export default function ChapterReviewsPage() {
  return (
    <Suspense fallback={<main className="mx-auto max-w-3xl px-4 py-10 text-sm text-slate-500">Loading…</main>}>
      <ChapterReviews />
    </Suspense>
  );
}
