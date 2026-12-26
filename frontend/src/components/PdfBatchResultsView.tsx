"use client";

import type { SolvePdfResponse } from "@/lib/types";
import CollapsibleSection from "./CollapsibleSection";
import MathRenderer from "./MathRenderer";
import SolutionView from "./SolutionView";

export default function PdfBatchResultsView({ result }: { result: SolvePdfResponse }) {
  const solvedCount = result.results.filter((r) => r.solution).length;

  return (
    <div className="flex flex-col gap-3">
      <p className="text-sm font-medium text-slate-700">
        Solved {solvedCount} of {result.questions_found} question{result.questions_found === 1 ? "" : "s"}.
      </p>
      {result.results.map((r) => (
        <CollapsibleSection
          key={r.question_number}
          title={`Question ${r.question_number}${r.error ? " — could not solve" : ""}`}
          defaultOpen={result.results.length === 1}
        >
          <div className="mb-3 rounded-lg bg-slate-50 p-3">
            <MathRenderer text={r.question_text} />
          </div>
          {r.solution && <SolutionView solution={r.solution} />}
          {r.error && <p className="text-sm text-red-600">{r.error}</p>}
        </CollapsibleSection>
      ))}
    </div>
  );
}
