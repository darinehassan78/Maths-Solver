"use client";

import type { SimilarQuestionResponse } from "@/lib/types";
import MathRenderer from "./MathRenderer";

export default function SimilarQuestionView({ result }: { result: SimilarQuestionResponse }) {
  return (
    <div className="flex flex-col gap-3">
      <div className="rounded-lg border-2 border-brand-600 bg-brand-50 px-4 py-3">
        <p className="text-xs font-semibold uppercase tracking-wide text-brand-700">New practice question</p>
        <div className="mt-1 text-base font-medium text-brand-900">
          <MathRenderer text={result.new_question} />
        </div>
      </div>
      <div className="rounded-lg border border-slate-200 bg-white px-4 py-3 text-sm">
        <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Topic</p>
        <p>{result.topic}</p>
        <p className="mt-2 text-xs font-semibold uppercase tracking-wide text-slate-500">Tests</p>
        <MathRenderer text={result.tests_concept} />
      </div>
    </div>
  );
}
