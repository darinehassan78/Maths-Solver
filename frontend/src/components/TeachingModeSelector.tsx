"use client";

import type { TeachingMode } from "@/lib/types";

const DESCRIPTIONS: Record<TeachingMode, string> = {
  teach_me: "Detailed explanation that builds understanding.",
  exam_solution: "Concise, exam-style working only.",
  hint: "Only the next useful hint — no full solution.",
  check_my_work: "Upload/paste your own attempt; find the mistake.",
  similar_question: "Generate a new practice question on the same concept.",
};

export default function TeachingModeSelector({
  modes,
  mode,
  onChange,
}: {
  modes: { value: TeachingMode; label: string }[];
  mode: TeachingMode;
  onChange: (value: TeachingMode) => void;
}) {
  return (
    <div className="flex flex-col gap-2">
      <span className="text-sm font-medium text-slate-700">Teaching mode</span>
      <div className="flex flex-wrap gap-2">
        {modes.map((m) => (
          <button
            key={m.value}
            type="button"
            title={DESCRIPTIONS[m.value]}
            onClick={() => onChange(m.value)}
            className={`rounded-full border px-3 py-1.5 text-sm transition ${
              mode === m.value
                ? "border-brand-600 bg-brand-600 text-white"
                : "border-slate-300 bg-white text-slate-700 hover:border-brand-400"
            }`}
          >
            {m.label}
          </button>
        ))}
      </div>
      <p className="text-xs text-slate-500">{DESCRIPTIONS[mode]}</p>
    </div>
  );
}
