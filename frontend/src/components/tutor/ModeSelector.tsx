"use client";

import type { TutorMode } from "@/lib/tutorTypes";

const DESCRIPTIONS: Record<TutorMode, string> = {
  guided: "Ada asks questions and guides you there — she won't just give the answer.",
  explain: "Ada walks through the full solution, one step at a time.",
  quick: "Short, check-your-work style explanations.",
  teach_me: "Ada teaches the topic itself before/around the problem.",
  revision: "Ada quizzes you and adjusts the difficulty.",
};

export default function ModeSelector({
  modes,
  mode,
  onChange,
}: {
  modes: { value: TutorMode; label: string }[];
  mode: TutorMode;
  onChange: (value: TutorMode) => void;
}) {
  return (
    <div className="flex flex-col gap-1.5">
      <div className="flex flex-wrap gap-1.5">
        {modes.map((m) => (
          <button
            key={m.value}
            type="button"
            title={DESCRIPTIONS[m.value]}
            onClick={() => onChange(m.value)}
            className={`rounded-full border px-3 py-1 text-xs font-medium transition ${
              mode === m.value
                ? "border-tutor-violet bg-tutor-violet text-white"
                : "border-slate-300 bg-white text-slate-600 hover:border-tutor-violet"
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
