"use client";

import type { CheckWorkResponse } from "@/lib/types";
import MathRenderer from "./MathRenderer";

export default function CheckWorkView({ result }: { result: CheckWorkResponse }) {
  return (
    <div className="flex flex-col gap-4">
      <div className="rounded-lg border border-slate-200 bg-white px-4 py-3 text-sm">
        <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-slate-500">Your approach</p>
        <MathRenderer text={result.student_approach_summary} />
      </div>

      {result.is_fully_correct ? (
        <div className="rounded-lg border-2 border-emerald-500 bg-emerald-50 px-4 py-3 text-sm text-emerald-900">
          <p className="font-semibold">✓ Your working is fully correct</p>
          <MathRenderer text={result.overall_feedback} />
        </div>
      ) : (
        <div className="rounded-lg border-2 border-amber-500 bg-amber-50 px-4 py-3 text-sm text-amber-900">
          <p className="font-semibold">First error found</p>
          <p className="mt-1">
            <MathRenderer text={result.first_error_step ?? ""} />
          </p>
          <p className="mt-2 font-semibold">Why it's wrong</p>
          <MathRenderer text={result.error_explanation ?? ""} />
          <p className="mt-2 font-semibold">Correction</p>
          <MathRenderer text={result.correction ?? ""} />
        </div>
      )}

      <div className="rounded-lg border border-slate-200 bg-white px-4 py-3 text-sm">
        <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-slate-500">Overall feedback</p>
        <MathRenderer text={result.overall_feedback} />
      </div>
    </div>
  );
}
