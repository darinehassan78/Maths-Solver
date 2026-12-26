"use client";

import { useState } from "react";
import MathRenderer from "@/components/MathRenderer";
import type { PracticeQuestion } from "@/lib/notesTypes";
import StickyNote from "./StickyNote";

export default function PracticeQuestionCard({
  question,
  label,
  color = "blue",
  className = "",
}: {
  question: PracticeQuestion;
  label: string;
  color?: "blue" | "pink";
  className?: string;
}) {
  const [revealed, setRevealed] = useState(false);

  return (
    <StickyNote color={color} tilt={color === "pink" ? "right" : "left"} className={className}>
      <p className="mb-2 text-xs font-bold uppercase tracking-wide opacity-80">{label}</p>
      <p className="mb-3 text-base font-medium">
        <MathRenderer text={question.prompt} />
      </p>

      <button
        type="button"
        onClick={() => setRevealed((v) => !v)}
        className="print-hide rounded-full bg-white/90 px-3 py-1.5 text-xs font-bold text-notes-ink transition hover:bg-white"
      >
        {revealed ? "Hide answer" : "Reveal answer"}
      </button>

      {/* On paper the answers are printed together at the end of the notes
          (PrintedAnswers), so they don't give the question away. */}
      {revealed && (
        <div className="print-hide mt-3 rounded-lg bg-white/90 p-3 text-notes-ink">
          <MathRenderer text={question.answer} />
        </div>
      )}
    </StickyNote>
  );
}
