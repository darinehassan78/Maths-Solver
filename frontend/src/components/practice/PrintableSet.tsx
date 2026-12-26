"use client";

import Link from "next/link";
import { useEffect, useState, type CSSProperties } from "react";
import MathRenderer from "@/components/MathRenderer";
import NoteDiagramView from "@/components/notes/NoteDiagramView";
import type { NoteDiagram } from "@/lib/notesTypes";
import { SECTION_COLOURS } from "@/lib/sectionColours";

// One printable practice set (the private IB past papers and the Edexcel
// chapter reviews), as two PDFs: questions only (each with a dotted answer
// box, like the exam paper) or questions with Logic's model answers.

export interface Part {
  label: string;
  marks: number | null;
  steps: string[];
  answer: string;
  diagrams?: NoteDiagram[];
}
export interface Question {
  n: number;
  label?: string;
  marks: number | null;
  topic: number | null;
  subtopic: string;
  parts: Part[];
  image: string;
  paper_label: string;
  group?: string; // a topic heading the question sits under ("Fractions (p7-8)")
  note?: string; // e.g. "(d)-(e) use the binomial distribution (not on your list)"
  space?: number | null; // answer lines (8.5 mm each) the question needs
  // live site, logged out / trial ended: the backend sent the question with
  // part labels only, no model answers (app/billing/access.py)
  answers_locked?: boolean;
}
export type AnswerMode = "after" | "end" | "hidden";

export interface PrintableSetProps {
  title: string;
  questions: Question[];
  kicker: string; // e.g. "IB Mathematics AA SL · Paper 2"
  docTitle: string; // page title and PDF file name, e.g. "May 2023 TZ1 Paper 2 – IB AA SL Paper 2"
  note: string; // e.g. "calculator (GDC) allowed"
  backHref: string;
  backLabel: string;
  initialMode: AnswerMode;
  questionName: (q: Question) => string; // e.g. "Question 3", "Challenge"
  // short questions (a revision guide): several to a page, each with just the
  // answer lines it needs, under its topic heading — instead of one per page
  compact?: boolean;
}

export default function PrintableSet(props: PrintableSetProps) {
  // Locked previews: show the questions only and invite the student to join.
  const locked = props.questions.some((q) => q.answers_locked);
  if (!locked) return <PrintableSetInner {...props} />;
  return (
    <>
      <div className="print-hide mx-auto mt-6 max-w-3xl px-4">
        <div className="rounded-xl border-2 border-notes-magenta/40 bg-pink-50 px-4 py-3 text-sm text-notes-ink">
          <b>Model answers are for members.</b> Start your free week to see every worked answer, then it&apos;s $30/month.{" "}
          <Link href="/signup" className="font-bold text-notes-magenta underline">Start free week</Link>
          {" · "}
          <Link href="/account" className="font-bold text-notes-magenta underline">Subscribe</Link>
        </div>
      </div>
      <PrintableSetInner {...props} initialMode="hidden" questions={props.questions.map((q) => ({ ...q, parts: [] }))} />
    </>
  );
}

function PrintableSetInner({ title, questions, kicker, docTitle, note, backHref, backLabel, initialMode, questionName, compact = false }: PrintableSetProps) {
  const [mode, setMode] = useState<AnswerMode>(initialMode);
  const base = docTitle;
  useEffect(() => {
    document.title = docTitle;
  }, [docTitle]);

  // Two separate PDFs: switch the layout, name the file after the set and
  // the version (the browser uses the page title as the PDF file name),
  // then open Save as PDF once the new layout has rendered.
  const printAs = (m: AnswerMode, version: string) => {
    const before = mode;
    setMode(m);
    document.title = `${base} – ${version}`;
    window.setTimeout(() => {
      window.print();
      document.title = base;
      setMode(before);
    }, 300);
  };

  const unsolved = questions.filter((q) => q.parts.length === 0).length;
  return (
    <main className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8 print:max-w-none print:gap-4 print:p-0">
      <div className="print-hide flex flex-wrap items-center justify-between gap-3">
        <Link href={backHref} className="text-sm font-medium text-notes-blue hover:underline">← {backLabel}</Link>
        <div className="flex flex-wrap items-center gap-2 text-xs">
          {unsolved < questions.length && (
            <button type="button" onClick={() => setMode(mode === "hidden" ? "after" : "hidden")}
              className="rounded-full border-2 border-notes-magenta px-4 py-1.5 font-bold text-notes-magenta hover:bg-pink-50">
              {mode === "hidden" ? "Show model answers" : "Hide model answers"}
            </button>
          )}
          <button type="button" onClick={() => printAs("hidden", "Questions")}
            className="rounded-full border-2 border-notes-ink px-4 py-1.5 font-bold text-notes-ink hover:bg-slate-100">
            Questions only PDF
          </button>
          <button type="button" onClick={() => printAs("after", "Questions and model answers")} disabled={unsolved === questions.length}
            className="rounded-full bg-notes-ink px-4 py-1.5 font-bold text-white hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-40">
            Questions + model answers PDF
          </button>
        </div>
      </div>
      {unsolved > 0 && !questions.some((q) => q.answers_locked) && (
        <p className="print-hide rounded-lg border border-amber-300 bg-amber-50 px-3 py-2 text-xs text-amber-800">
          {unsolved === questions.length
            ? "Model answers for this set haven't been written yet — the questions-only PDF is ready."
            : `${unsolved} of ${questions.length} questions don't have a model answer yet.`}
        </p>
      )}
      <header className="print:break-inside-avoid">
        <p className="text-xs font-bold uppercase tracking-widest text-notes-magenta">{kicker}</p>
        <h1 className="notes-heading text-3xl text-notes-ink">{title}</h1>
        <p className="text-xs text-slate-500">
          {questions.length} questions · {note} · {mode === "hidden" ? "questions only" : "with model answers"}
        </p>
      </header>
      {/* These PDFs are A4 with fixed margins, so a question's page can be
          sized exactly and its answer box can fill the rest of the page. */}
      <style>{"@page { size: A4; margin: 12mm; }"}</style>
      {compact &&
        questions.map((q, i) => (
          <div key={`${q.paper_label}-${q.n}`} className="flex flex-col gap-2">
            {q.group && q.group !== questions[i - 1]?.group && (
              <TopicHeading text={q.group} index={new Set(questions.slice(0, i + 1).map((x) => x.group)).size - 1} />
            )}
            {/* questions only: the question and its lines stay together; with
                answers, a long answer may run on to the next page */}
            <section className={mode === "hidden" ? "avoid-break" : ""}>
              <div className="keep-with-next">
                <BookImage src={q.image} alt={`${q.paper_label} ${questionName(q)}`} />
              </div>
              {mode === "after" && q.parts.length > 0 && <ModelAnswer q={q} />}
              {mode === "hidden" && <LinedSpace lines={q.space ?? 6} />}
            </section>
          </div>
        ))}
      {!compact && questions.map((q, i) => {
        const long = isLong(q);
        // questions only: a short question and its box fill exactly one page
        const fillPage = mode === "hidden" && !long;
        const pageHeight = i === 0 ? "print:h-[240mm]" : "print:h-[268mm]";
        return (
          <section
            key={`${q.paper_label}-${q.n}`}
            className={`${i > 0 ? "print:break-before-page" : ""} ${fillPage ? `print:flex print:flex-col print:overflow-hidden ${pageHeight}` : ""}`}
          >
            {q.group && q.group !== questions[i - 1]?.group && (
              <div className="keep-with-next mb-2">
                <TopicHeading text={q.group} index={new Set(questions.slice(0, i + 1).map((x) => x.group)).size - 1} />
              </div>
            )}
            <p className="keep-with-next mb-1 text-xs font-semibold text-slate-500">
              {q.paper_label} · {questionName(q)}{q.marks ? ` · ${q.marks} marks` : ""}{q.subtopic && q.subtopic !== q.group ? ` · ${q.subtopic}` : ""}
            </p>
            {q.note && <p className="keep-with-next mb-1 text-xs font-medium text-amber-700">Note: {q.note}</p>}
            {/* eslint-disable-next-line @next/next/no-img-element */}
            {/* on paper a long question is scaled to fit one page under its heading */}
            <img
              src={q.image}
              alt={`${q.paper_label} ${questionName(q)}`}
              className={`w-full rounded border border-slate-200 bg-white print:mx-auto print:w-auto print:max-w-full print:flex-none ${fillPage ? "print:max-h-[175mm]" : "print:max-h-[24cm]"}`}
            />
            {mode === "after" && q.parts.length > 0 && <ModelAnswer q={q} />}
            {mode === "hidden" && <AnswerBox marks={q.marks} long={long} />}
          </section>
        );
      })}
      {mode === "end" && (
        <section className="print:break-before-page">
          <h2 className="notes-heading mb-3 text-2xl text-notes-ink">Model answers</h2>
          <div className="flex flex-col gap-4">
            {questions.map((q) => <ModelAnswer key={`a-${q.paper_label}-${q.n}`} q={q} title={`${q.paper_label} ${questionName(q)}`} />)}
          </div>
        </section>
      )}
    </main>
  );
}

const isLong = (q: Question) => (q.marks ?? 0) >= 10;

const HEADING_COLOURS = ["magenta", "blue", "purple", "green", "orange", "teal", "pink", "indigo"];

// A revision-guide topic heading, colour-coded like the book's.
function TopicHeading({ text, index }: { text: string; index: number }) {
  const c = SECTION_COLOURS[HEADING_COLOURS[index % HEADING_COLOURS.length]];
  return (
    <h2 className="keep-with-next notes-heading mt-3 border-b-2 pb-0.5 text-lg" style={{ color: c.ink, borderColor: c.solid }}>
      {text}
    </h2>
  );
}

// A question cut from the book, shown at the book's own print size (the
// crops are 150 dpi; CSS draws an image pixel at 96 dpi, so scale it down).
function BookImage({ src, alt }: { src: string; alt: string }) {
  const [width, setWidth] = useState<number | null>(null);
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img
      src={src}
      alt={alt}
      onLoad={(e) => setWidth((e.currentTarget.naturalWidth * 96) / 150)}
      style={width ? { width } : undefined}
      className="max-w-full bg-white"
    />
  );
}

// Answer lines for one short question: just as many as its answer needs.
function LinedSpace({ lines }: { lines: number }) {
  return (
    <div className="mt-1 border-l-2 border-slate-300 pl-3" style={{ ...DOTTED_LINES, height: `${lines * 8.5}mm`, backgroundPosition: "0 8mm" }} />
  );
}

// Dotted writing lines every 8.5 mm, drawn as a repeating background so
// they run right to the bottom of whatever height the box gets.
const DOTTED_LINES: CSSProperties = {
  backgroundImage: "radial-gradient(circle, #64748b 0.6px, transparent 0.9px)",
  backgroundSize: "2mm 8.5mm",
  backgroundPosition: "0 8mm",
};

// The exam-style answer box for the questions-only PDF. On paper, a short
// (Section A style) question's box fills the rest of its page; a long
// Section B question (10+ marks) gets a full page of lines on its own
// sheet, like the answer booklet. On screen it shows a preview height.
function AnswerBox({ marks, long }: { marks: number | null; long: boolean }) {
  const screenLines = long ? 27 : Math.max(8, Math.ceil((marks ?? 5) * 1.6));
  return (
    <div
      className={`mt-3 flex flex-col border-2 border-slate-700 px-4 pb-2 pt-1 ${
        long ? "print:h-[268mm] print:break-before-page" : "print:!min-h-[45mm] print:flex-1"
      }`}
      style={{ minHeight: `${screenLines * 8.5}mm` }}
    >
      {long && <p className="pt-1 text-xs font-semibold text-slate-500">Answer space · Question continued</p>}
      <div className="flex-1" style={DOTTED_LINES} />
    </div>
  );
}

// ------------------------------------------------------- model answers
// Styled from the stored structure (parts -> steps -> answer), no extra AI:
// each part gets its own colour, steps run down a numbered timeline, steps
// that state a formula/rule are boxed, GDC steps get a calculator panel, the
// key result of each working step is underlined, and the final answer is boxed.

const PART_COLOURS = ["blue", "purple", "teal", "orange", "pink", "green", "indigo"];
const FORMULA_WORD = /\b(formula|rule|law|theorem|identity|recall|definition)\b/i;
const USES_SOMETHING = /^\s*(using|use|apply|applying)\b/i;
const GDC_STEP = /\b(GDC|calculator|graphing display|solver|graph of .* on)\b/i;

// Underlines the last maths expression in a step, usually its result.
function UnderlineResult({ text, colour }: { text: string; colour: string }) {
  // only maths that states a result (has "=" or a number) is worth underlining, not a lone "−"
  const matches = [...text.matchAll(/\$[^$]+\$/g)].filter((m) => /\d|=\s*\S/.test(m[0].slice(1, -1)));
  const last = matches[matches.length - 1];
  if (!last || last.index === undefined) {
    // plain-text working ("angle = 90° − 34° = 56°."): underline what follows the last "="
    const eq = text.lastIndexOf("=");
    if (eq === -1 || !/\d/.test(text.slice(eq + 1))) return <MathRenderer text={text} />;
    const result = text.slice(eq + 1).replace(/[.\s]+$/, "");
    const tail = text.slice(eq + 1 + result.length + (text.slice(eq + 1).length - text.slice(eq + 1).trimStart().length));
    return (
      <>
        <MathRenderer text={text.slice(0, eq + 1) + " "} />
        <span className="inline-block border-b-[2.5px] pb-0.5 font-semibold" style={{ borderColor: colour }}>
          <MathRenderer text={result.trim()} />
        </span>
        <MathRenderer text={tail} />
      </>
    );
  }
  const before = text.slice(0, last.index);
  const after = text.slice(last.index + last[0].length);
  return (
    <>
      {before && <MathRenderer text={before} />}
      {/* a bottom border, because CSS underlines don't reach into KaTeX output */}
      <span className="inline-block border-b-[2.5px] pb-0.5" style={{ borderColor: colour }}>
        <MathRenderer text={last[0]} />
      </span>
      {after && <MathRenderer text={after} />}
    </>
  );
}

function Step({ text, n, c }: { text: string; n: number; c: (typeof SECTION_COLOURS)[string] }) {
  // a step that names a formula/rule is a formula step; "Using GDC: ..." is a calculator step
  // ("Recall the definition of an integer" has no formula in it: not boxed)
  const isFormula = (FORMULA_WORD.test(text) && /\$|=/.test(text)) || (USES_SOMETHING.test(text) && !GDC_STEP.test(text) && text.includes("$"));
  const isGdc = !isFormula && GDC_STEP.test(text);
  return (
    <li className="avoid-break relative flex gap-3">
      <span
        className="z-10 mt-0.5 flex h-6 w-6 shrink-0 items-center justify-center rounded-full text-xs font-bold text-white"
        style={{ backgroundColor: c.solid }}
      >
        {n}
      </span>
      {isFormula ? (
        <div className="flex-1 rounded-md border-2 px-3 py-2" style={{ borderColor: c.solid, backgroundColor: c.tint }}>
          <p className="mb-0.5 text-[10px] font-bold uppercase tracking-widest" style={{ color: c.ink }}>Formula</p>
          <MathRenderer text={text} />
        </div>
      ) : isGdc ? (
        <div className="flex-1 rounded-md border border-slate-300 bg-slate-100 px-3 py-2">
          <p className="mb-0.5 text-[10px] font-bold uppercase tracking-widest text-slate-600">GDC</p>
          <UnderlineResult text={text} colour={c.solid} />
        </div>
      ) : (
        <div className="flex-1 py-0.5 leading-relaxed">
          <UnderlineResult text={text} colour={c.solid} />
        </div>
      )}
    </li>
  );
}

function ModelAnswer({ q, title }: { q: Question; title?: string }) {
  return (
    <div className="mt-3 overflow-hidden rounded-xl border-2 border-emerald-300 bg-white text-sm text-notes-ink">
      <p className="bg-emerald-600 px-4 py-1.5 text-xs font-bold uppercase tracking-widest text-white">
        Model answer{title ? ` · ${title}` : ""}
      </p>
      <div className="flex flex-col gap-4 p-4">
        {q.parts.map((p, i) => {
          const c = SECTION_COLOURS[PART_COLOURS[i % PART_COLOURS.length]];
          return (
            <div key={i} className="rounded-lg border-l-4 pl-3" style={{ borderColor: c.solid }}>
              {(p.label || p.marks) && (
                <div className="keep-with-next mb-2 flex items-center gap-2">
                  {p.label && (
                    <span className="rounded-md px-2 py-0.5 text-sm font-bold text-white" style={{ backgroundColor: c.solid }}>
                      {p.label}
                    </span>
                  )}
                  {p.marks ? (
                    <span className="rounded-full px-2 py-0.5 text-[11px] font-semibold" style={{ backgroundColor: c.tint, color: c.ink }}>
                      {p.marks} {p.marks === 1 ? "mark" : "marks"}
                    </span>
                  ) : null}
                </div>
              )}
              <ol className="relative flex flex-col gap-2">
                {/* the timeline line behind the numbered circles */}
                <span aria-hidden className="absolute bottom-3 left-[11px] top-3 w-0.5" style={{ backgroundColor: c.line }} />
                {p.steps.map((s, j) => (
                  <Step key={j} text={s} n={j + 1} c={c} />
                ))}
              </ol>
              {/* the sketch / diagram the part asks for, drawn exactly by the backend */}
              {p.diagrams && p.diagrams.length > 0 && (
                <div className={`mt-3 grid gap-3 ${p.diagrams.length > 1 ? "sm:grid-cols-2 print:grid-cols-2" : "max-w-md"}`}>
                  {p.diagrams.map((d, k) => (
                    <div key={k} className="rounded-lg border" style={{ borderColor: c.line }}>
                      <NoteDiagramView diagram={d} />
                    </div>
                  ))}
                </div>
              )}
              <div
                className="avoid-break mt-3 inline-flex items-center gap-3 rounded-lg border-2 border-amber-500 bg-amber-50 px-3 py-2"
              >
                <span className="text-[10px] font-bold uppercase tracking-widest text-amber-700">Final answer</span>
                <span className="text-base font-bold">
                  <MathRenderer text={p.answer} />
                </span>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
