"use client";

import { useState } from "react";
import type { SolveResponse } from "@/lib/types";
import FunctionGraph from "./FunctionGraph";
import MathRenderer from "./MathRenderer";
import StepCard from "./StepCard";
import { BulbDoodle, PencilDoodle, StarDoodle, WarningDoodle } from "./notes/Doodle";

// While Logic is still writing (live solve), what the status badge says.
const LIVE_BADGE: Record<string, string> = {
  writing: "✍ Writing…",
  checking: "🔍 Checking the answer…",
  revising: "✍ Fixing a mistake…",
};

// The model answer, styled like the study notes: coloured cards, numbered
// colour-coded steps, and the final answer boxed and highlighted.
// `liveStage` is set while the answer is still being written (POST
// /api/solve/stream): parts appear as they are finished and the badge shows
// progress instead of the verification result.
export default function SolutionView({ solution, liveStage }: { solution: SolveResponse; liveStage?: string }) {
  const { classification, verification } = solution;
  const live = Boolean(liveStage);
  const stillWritingSteps = live && liveStage !== "checking" && !solution.final_answer;

  return (
    <div className="flex flex-col gap-5">
      <div className="flex flex-wrap items-center gap-2">
        <Badge>{classification.topic}</Badge>
        {classification.subtopic && <Badge>{classification.subtopic}</Badge>}
        <Badge>{classification.curriculum}</Badge>
        {classification.level && <Badge>{classification.level}</Badge>}
        {classification.difficulty && <Badge tone="neutral">{classification.difficulty}</Badge>}
        {solution.command_term && <Badge tone="neutral">Command term: {solution.command_term}</Badge>}
        {live ? (
          <span className="animate-pulse">
            <Badge tone="neutral">{LIVE_BADGE[liveStage!] ?? "✍ Writing…"}</Badge>
          </span>
        ) : verification.is_correct ? (
          <Badge tone="success">✓ Verified</Badge>
        ) : (
          <Badge tone="warning">⚠ Verification flagged an issue</Badge>
        )}
        {verification.revised && <Badge tone="neutral">Revised after verification</Badge>}
      </div>

      {(!live || solution.given || solution.find) && (
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
          <InfoCard label="Given" icon="📋" solid="#1e6bff" tint="#eef4ff">
            <MathRenderer text={solution.given} />
          </InfoCard>
          <InfoCard label="Find" icon="🎯" solid="#d6006f" tint="#fff0f7">
            <MathRenderer text={solution.find} />
          </InfoCard>
        </div>
      )}

      {(!live || solution.method_chosen) && (
        <div className="sticky-note bg-notes-lime/25 p-4 text-notes-ink" style={{ borderLeft: "6px solid #7ed957" }}>
          <p className="notes-heading flex items-center gap-2 text-xl">
            <BulbDoodle className="h-6 w-6 shrink-0" /> Method
          </p>
          <p className="mt-1 text-base font-semibold">
            <MathRenderer text={solution.method_chosen} />
          </p>
          {solution.method_rationale && (
            <p className="mt-1 text-sm text-slate-700">
              <MathRenderer text={solution.method_rationale} />
            </p>
          )}
        </div>
      )}

      {(solution.steps.length > 0 || (stillWritingSteps && solution.method_chosen)) && (
        <div className="flex flex-col gap-3">
          <p className="notes-heading flex items-center gap-2 text-2xl text-notes-ink">
            <PencilDoodle className="h-6 w-6 shrink-0 text-notes-orange" /> Working
          </p>
          {solution.steps.map((step, i) => {
            // Multi-part questions: a "Part (a)" heading where each part's working starts.
            const part = partOf(step.work);
            const startsPart = part !== null && part !== partOf(solution.steps[i - 1]?.work ?? "");
            return (
              <div key={step.step_number} className="flex flex-col gap-3">
                {startsPart && (
                  <p className="mt-2 flex items-center gap-2 text-lg font-bold text-notes-magenta">
                    <span className="inline-flex min-w-[2.5rem] items-center justify-center rounded-full border-2 border-notes-ink bg-notes-magenta px-2 py-0.5 text-base text-white">
                      {part}
                    </span>
                    Part {part}
                    <span className="h-0.5 flex-1 rounded bg-notes-magenta/30" />
                  </p>
                )}
                <StepCard step={step} index={i} />
              </div>
            );
          })}
          {stillWritingSteps && (
            <p className="animate-pulse rounded-xl border-2 border-dashed border-slate-200 px-4 py-3 text-sm text-slate-400">
              ✍ Writing the next step…
            </p>
          )}
        </div>
      )}

      {solution.calculation_check && (
        <Fold title="Check your answer" icon="🔍" accent="#8b5cf6">
          <MathRenderer text={solution.calculation_check} />
        </Fold>
      )}

      {(!live || solution.final_answer) && (
        <div className="rounded-2xl border-[3px] border-notes-ink bg-notes-paper px-5 py-4 shadow-[4px_4px_0_0_#1b1530]">
          <p className="notes-heading flex items-center gap-2 text-xl text-notes-magenta">
            <StarDoodle className="h-6 w-6 shrink-0 text-notes-yellow" /> Final answer
          </p>
          <FinalAnswerBody text={solution.final_answer} />
        </div>
      )}

      {solution.graph && solution.graph.curves.length > 0 && (
        <div className="rounded-xl border border-slate-200 bg-white p-3 shadow-sm">
          <p className="notes-heading mb-2 text-lg text-notes-blue">📈 Sketch</p>
          <FunctionGraph spec={solution.graph} />
        </div>
      )}

      {!live && !verification.is_correct && (
        <div className="rounded-xl border-2 border-amber-300 bg-amber-50 px-4 py-3 text-sm text-amber-900">
          <p className="flex items-center gap-2 font-semibold">
            <WarningDoodle className="h-5 w-5 shrink-0" /> Verification notes
          </p>
          <ul className="mt-1 list-disc pl-5">
            {verification.issues.map((issue, i) => (
              <li key={i}>{issue}</li>
            ))}
          </ul>
          {verification.corrected_final_answer && (
            <p className="mt-1">
              Independently re-derived answer: <MathRenderer text={verification.corrected_final_answer} />
            </p>
          )}
        </div>
      )}

      {solution.calculator_notes && <CalculatorCard notes={solution.calculator_notes} />}

      {solution.uncertainty_notes && (
        <div className="rounded-xl border-2 border-amber-300 bg-amber-50 px-4 py-3 text-sm text-amber-900">
          <p className="font-semibold">Uncertainty flagged by the tutor</p>
          <MathRenderer text={solution.uncertainty_notes} />
        </div>
      )}

      {solution.why_method_works && <WhyItWorksCard text={solution.why_method_works} />}

      {solution.alternative_methods.length > 0 && <AlternativeMethodsCard methods={solution.alternative_methods} />}

      {solution.knowledge_citations.length > 0 && (
        <Fold title="Sources consulted" icon="📚" accent="#64748b">
          <ul className="list-disc pl-5">
            {solution.knowledge_citations.map((c, i) => (
              <li key={i}>
                <a href={c.source_url} target="_blank" rel="noreferrer" className="text-brand-600 hover:underline">
                  {c.source_title}
                </a>{" "}
                <span className="text-xs text-slate-400">(match {Math.round(c.similarity * 100)}%)</span>
              </li>
            ))}
          </ul>
        </Fold>
      )}
    </div>
  );
}

// A part label at the start of a final-answer line: "**(a)**", "(b)(ii)", "**(c)**:" ...
const PART_LABEL = /^\*{0,2}\s*((?:\((?:[a-z]|[ivx]{1,4})\))+)\s*\*{0,2}\s*[:.]?\s*/i;

// The top-level part a step belongs to ("(b)" for "**(b)(ii)** ..."), or null.
function partOf(work: string): string | null {
  const m = work.trimStart().match(PART_LABEL);
  return m ? m[1].match(/^\([^)]*\)/)![0].toLowerCase() : null;
}

// The final answer. A question with parts gets one row per part, each with a
// round label chip (a), (b), (c) next to its own highlighted answer; a
// single answer looks exactly as before.
function FinalAnswerBody({ text }: { text: string }) {
  const lines = paragraphs(text);
  const rows = lines.map((line) => {
    const m = line.match(PART_LABEL);
    return m ? { label: m[1], body: line.slice(m[0].length) } : { label: null, body: line };
  });
  if (lines.length <= 1 && !rows[0]?.label) {
    return (
      <div className="mt-2 text-xl font-semibold text-notes-ink">
        <span className="highlight-box">
          <span>
            <MathRenderer text={text} />
          </span>
        </span>
      </div>
    );
  }
  return (
    <div className="mt-3 space-y-2.5">
      {rows.map((row, i) => (
        <div key={i} className="flex items-start gap-3 text-xl font-semibold text-notes-ink">
          {row.label ? (
            <span className="mt-0.5 inline-flex min-w-[2.5rem] shrink-0 items-center justify-center rounded-full border-2 border-notes-ink bg-notes-magenta px-2 py-0.5 text-base font-bold text-white">
              {row.label}
            </span>
          ) : (
            <span className="min-w-[2.5rem] shrink-0" />
          )}
          <span className="highlight-box">
            <span>
              <MathRenderer text={row.body} />
            </span>
          </span>
        </div>
      ))}
    </div>
  );
}

// Text split into paragraphs on line breaks (blank lines or single ones).
function paragraphs(text: string): string[] {
  return text
    .split(/\n+/)
    .map((p) => p.trim())
    .filter(Boolean);
}

// A coloured, collapsible section card (open by default) with an icon disc.
function SectionCard({
  title,
  icon,
  solid,
  tint,
  children,
}: {
  title: string;
  icon: string;
  solid: string;
  tint: string;
  children: React.ReactNode;
}) {
  const [open, setOpen] = useState(true);
  return (
    <section
      className="overflow-hidden rounded-2xl border-2 shadow-sm"
      style={{ borderColor: `${solid}55`, background: `linear-gradient(135deg, ${tint} 0%, #ffffff 70%)` }}
    >
      <button type="button" onClick={() => setOpen((v) => !v)} className="flex w-full items-center gap-3 px-4 py-3 text-left">
        <span
          aria-hidden
          className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full text-lg shadow-sm"
          style={{ backgroundColor: solid }}
        >
          {icon}
        </span>
        <span className="notes-heading flex-1 text-xl" style={{ color: solid }}>
          {title}
        </span>
        <span className="text-xs font-medium text-slate-400">{open ? "Hide ▲" : "Show ▼"}</span>
      </button>
      {open && <div className="px-4 pb-4">{children}</div>}
    </section>
  );
}

function WhyItWorksCard({ text }: { text: string }) {
  const [first, ...rest] = paragraphs(text);
  return (
    <SectionCard title="Why this method works" icon="💡" solid="#1e6bff" tint="#e6efff">
      <div className="flex flex-col gap-3 text-[15px] leading-relaxed text-notes-ink">
        <div className="rounded-xl border-l-4 border-[#1e6bff] bg-white/80 px-4 py-3 shadow-sm">
          <p className="mb-1 text-[11px] font-bold uppercase tracking-widest text-[#1e6bff]">Key idea</p>
          <MathRenderer text={first} />
        </div>
        {rest.map((p, i) => (
          <p key={i} className="flex gap-2 px-1">
            <span aria-hidden className="mt-0.5 font-bold text-[#1e6bff]">→</span>
            <span>
              <MathRenderer text={p} />
            </span>
          </p>
        ))}
      </div>
    </SectionCard>
  );
}

const ALT_COLOURS = [
  { solid: "#ff7a29", tint: "#fff3eb" },
  { solid: "#0d9488", tint: "#e9f8f6" },
  { solid: "#8b5cf6", tint: "#f3efff" },
  { solid: "#d6006f", tint: "#fff0f7" },
];

// "First derivative test: check the sign ..." -> name + description, when
// the entry starts with a short name and a colon (outside any maths).
function splitMethodName(entry: string): { name: string | null; body: string } {
  const colon = entry.indexOf(":");
  if (colon > 0 && colon <= 70 && !entry.slice(0, colon).includes("$")) {
    const body = entry.slice(colon + 1).trim();
    // "graph y = ..." after the name reads better as "Graph y = ..."
    const capitalised = /^[a-z]/.test(body) ? body.charAt(0).toUpperCase() + body.slice(1) : body;
    return { name: entry.slice(0, colon).replace(/\*\*/g, "").trim(), body: capitalised };
  }
  return { name: null, body: entry };
}

function AlternativeMethodsCard({ methods }: { methods: string[] }) {
  return (
    <SectionCard title="Alternative methods" icon="🔀" solid="#ff7a29" tint="#fff1e6">
      <p className="mb-3 px-1 text-sm text-slate-600">Other correct ways to reach the same answer:</p>
      <ol className="flex flex-col gap-3">
        {methods.map((m, i) => {
          const c = ALT_COLOURS[i % ALT_COLOURS.length];
          const { name, body } = splitMethodName(m);
          return (
            <li
              key={i}
              className="rounded-xl border px-4 py-3 shadow-sm"
              style={{ backgroundColor: c.tint, borderColor: `${c.solid}40`, borderLeft: `6px solid ${c.solid}` }}
            >
              <div className="flex flex-wrap items-center gap-2">
                <span className="rounded-full px-2.5 py-0.5 text-[11px] font-bold uppercase tracking-wide text-white" style={{ backgroundColor: c.solid }}>
                  Method {i + 2}
                </span>
                {name && (
                  <span className="text-base font-bold" style={{ color: c.solid }}>
                    {name}
                  </span>
                )}
              </div>
              <div className="mt-1.5 text-[15px] leading-relaxed text-notes-ink">
                <MathRenderer text={body} />
              </div>
            </li>
          );
        })}
      </ol>
    </SectionCard>
  );
}

// Keystrokes as numbered key-cap rows when the notes are written as
// "1. ...\n2. ..." lines; any other lines are shown as plain tips.
function CalculatorCard({ notes }: { notes: string }) {
  const lines = paragraphs(notes);
  return (
    <section className="overflow-hidden rounded-2xl border-2 border-[#1b1530] shadow-[4px_4px_0_0_#1b1530]">
      <div className="flex items-center gap-3 bg-[#1b1530] px-4 py-2.5">
        <span aria-hidden className="text-2xl">🧮</span>
        <div className="flex-1">
          <p className="notes-heading text-lg leading-tight text-white">Graphing calculator</p>
          <p className="text-[11px] font-semibold uppercase tracking-widest text-[#ffd23f]">Casio fx-CG50</p>
        </div>
        <span className="rounded-md bg-[#c8f7c5] px-2 py-1 font-mono text-[11px] font-bold text-[#14532d] shadow-inner">GDC</span>
      </div>
      <ol className="flex flex-col gap-2 bg-[#fff9e0] px-4 py-3">
        {lines.map((line, i) => {
          const step = line.match(/^(\d+)[.)]\s+([\s\S]*)$/);
          return (
            <li key={i} className="flex items-start gap-3 text-[15px] leading-relaxed text-notes-ink">
              {step ? (
                <span
                  aria-hidden
                  className="mt-0.5 flex h-7 min-w-[1.75rem] shrink-0 items-center justify-center rounded-md border border-slate-300 border-b-[3px] bg-white text-sm font-bold text-[#1b1530] shadow-sm"
                >
                  {step[1]}
                </span>
              ) : (
                <span aria-hidden className="mt-0.5 shrink-0 text-lg leading-none text-[#e0a800]">✦</span>
              )}
              <span className="pt-0.5">
                <MathRenderer text={step ? step[2] : line.replace(/^[-•]\s+/, "")} />
              </span>
            </li>
          );
        })}
      </ol>
    </section>
  );
}

function InfoCard({
  label,
  icon,
  solid,
  tint,
  children,
}: {
  label: string;
  icon: string;
  solid: string;
  tint: string;
  children: React.ReactNode;
}) {
  return (
    <div className="rounded-xl border px-4 py-3 text-sm shadow-sm" style={{ backgroundColor: tint, borderColor: `${solid}40`, borderLeft: `6px solid ${solid}` }}>
      <p className="notes-heading mb-1 text-lg" style={{ color: solid }}>
        <span aria-hidden>{icon}</span> {label}
      </p>
      <div className="text-base text-notes-ink">{children}</div>
    </div>
  );
}

function Fold({ title, icon, accent, children }: { title: string; icon: string; accent: string; children: React.ReactNode }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm" style={{ borderLeft: `6px solid ${accent}` }}>
      <button type="button" onClick={() => setOpen((v) => !v)} className="flex w-full items-center justify-between px-4 py-2 text-left">
        <span className="notes-heading text-lg" style={{ color: accent }}>
          <span aria-hidden>{icon}</span> {title}
        </span>
        <span className="text-xs text-slate-400">{open ? "▲" : "▼"}</span>
      </button>
      {open && <div className="border-t border-slate-100 px-4 py-3 text-sm text-slate-700">{children}</div>}
    </div>
  );
}

function Badge({ children, tone = "brand" }: { children: React.ReactNode; tone?: "brand" | "success" | "warning" | "neutral" }) {
  const toneClasses = {
    brand: "bg-brand-100 text-brand-800",
    success: "bg-emerald-100 text-emerald-800",
    warning: "bg-amber-100 text-amber-800",
    neutral: "bg-slate-100 text-slate-700",
  } as const;
  return <span className={`rounded-full px-2.5 py-0.5 text-xs font-medium ${toneClasses[tone]}`}>{children}</span>;
}
