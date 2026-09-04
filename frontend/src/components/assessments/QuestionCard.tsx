"use client";

import { useRef, useState } from "react";
import MathRenderer from "@/components/MathRenderer";
import type { MarkResult, Question } from "@/lib/assessmentsTypes";
import { toLatexPreview } from "@/lib/mathPreview";
import DifficultyBadge from "./DifficultyBadge";
import DiagramRenderer from "./DiagramRenderer";
import SymbolToolbar from "./SymbolToolbar";

export default function QuestionCard({
  question,
  index,
  total,
  result,
  revealed,
  answered,
  onSubmit,
}: {
  question: Question;
  index: number;
  total: number;
  result: MarkResult | null;
  revealed: boolean;
  answered: boolean;
  onSubmit: (answer: string) => void;
}) {
  const [answer, setAnswer] = useState("");
  const inputRef = useRef<HTMLInputElement>(null);
  const submitted = answered;

  return (
    <div className="rounded-2xl border border-assess-teal/15 bg-white p-5 shadow-sm">
      <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500">
        <span className="font-semibold text-assess-ink">
          Question {index + 1} of {total}
        </span>
        <div className="flex items-center gap-2">
          <DifficultyBadge difficulty={question.difficulty} label={question.difficulty_label} />
          <span className="rounded-full bg-slate-100 px-2.5 py-0.5 font-semibold text-slate-700">
            {question.marks} mark{question.marks === 1 ? "" : "s"}
          </span>
          <span
            className="rounded-full bg-slate-100 px-2.5 py-0.5 font-semibold text-slate-700"
            title={question.calculator_allowed ? "Calculator allowed" : "Non-calculator"}
          >
            {question.calculator_allowed ? "🖩 Calculator" : "✏️ Non-calc"}
          </span>
        </div>
      </div>

      <p className="mt-3 text-xs uppercase tracking-wide text-assess-teal">
        {question.topic} · {question.subtopic}
      </p>

      <div className="mt-2 text-base text-slate-900">
        <MathRenderer text={question.question} />
      </div>

      {question.diagram && <DiagramRenderer diagram={question.diagram} />}

      {!submitted ? (
        <form
          className="mt-4 space-y-2"
          onSubmit={(e) => {
            e.preventDefault();
            onSubmit(answer);
          }}
        >
          <SymbolToolbar inputRef={inputRef} value={answer} onChange={setAnswer} />
          <div className="flex flex-wrap items-center gap-2">
            <input
              ref={inputRef}
              type="text"
              value={answer}
              onChange={(e) => setAnswer(e.target.value)}
              placeholder="Type your answer…"
              className="flex-1 min-w-[12rem] rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-assess-teal focus:outline-none"
            />
            <button
              type="submit"
              className="rounded-lg bg-assess-teal px-4 py-2 text-sm font-semibold text-white hover:opacity-90"
            >
              Submit
            </button>
          </div>
          {answer.trim() && (
            <div className="rounded-lg bg-assess-paper px-3 py-2 text-sm">
              <span className="mr-2 text-xs font-semibold uppercase tracking-wide text-slate-400">Preview</span>
              <MathRenderer text={`$${toLatexPreview(answer)}$`} />
            </div>
          )}
        </form>
      ) : (
        <div className="mt-4 space-y-3">
          {revealed && result && (
            <div
              className={`rounded-lg px-3 py-2 text-sm font-semibold ${
                result.correct ? "bg-emerald-50 text-emerald-800" : "bg-rose-50 text-rose-800"
              }`}
            >
              {result.correct ? "✓ Correct" : "✗ Not quite"} — {result.marks_awarded}/{result.marks_available} marks
            </div>
          )}

          {revealed && (
            <details className="rounded-lg border border-slate-200 p-3 text-sm">
              <summary className="cursor-pointer font-semibold text-assess-teal">Worked solution & mark scheme</summary>
              <ol className="mt-3 space-y-2">
                {question.worked_solution.map((step) => (
                  <li key={step.step_number}>
                    <MathRenderer text={step.work} className="block font-medium" />
                    <span className="text-slate-600">{step.explanation}</span>
                  </li>
                ))}
              </ol>
              <ul className="mt-3 space-y-1 border-t border-slate-100 pt-3 text-xs text-slate-600">
                {question.mark_scheme.map((point, i) => (
                  <li key={i}>
                    <span className="font-mono font-semibold text-assess-teal">{point.code}</span> {point.description}
                  </li>
                ))}
              </ul>
              {question.common_mistakes.length > 0 && (
                <div className="mt-3 border-t border-slate-100 pt-3 text-xs text-slate-600">
                  <p className="font-semibold text-slate-700">Common mistakes:</p>
                  <ul className="mt-1 list-disc space-y-1 pl-4">
                    {question.common_mistakes.map((m, i) => (
                      <li key={i}>{m}</li>
                    ))}
                  </ul>
                </div>
              )}
            </details>
          )}

          {!revealed && <p className="text-sm text-slate-500">Answer recorded — solutions unlock when the assessment is submitted.</p>}
        </div>
      )}
    </div>
  );
}
