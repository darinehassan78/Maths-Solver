"use client";

import { useState } from "react";
import MathRenderer from "./MathRenderer";

export default function QuestionInput({
  value,
  onChange,
  placeholder = "Type or paste your maths question here. You can use LaTeX, e.g. Solve $x^2 - 5x + 6 = 0$.",
}: {
  value: string;
  onChange: (value: string) => void;
  placeholder?: string;
}) {
  const [showPreview, setShowPreview] = useState(false);

  return (
    <div className="flex flex-col gap-2">
      <div className="flex items-center justify-between">
        <span className="text-sm font-medium text-slate-700">Question</span>
        <button
          type="button"
          onClick={() => setShowPreview((v) => !v)}
          className="text-xs font-medium text-brand-600 hover:underline"
        >
          {showPreview ? "Hide LaTeX preview" : "Show LaTeX preview"}
        </button>
      </div>
      <textarea
        className="min-h-[120px] rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-brand-500 focus:outline-none focus:ring-2 focus:ring-brand-200"
        placeholder={placeholder}
        value={value}
        onChange={(e) => onChange(e.target.value)}
      />
      {showPreview && value.trim() && (
        <div className="rounded-lg border border-dashed border-slate-300 bg-slate-50 p-3 text-sm">
          <MathRenderer text={value} />
        </div>
      )}
    </div>
  );
}
