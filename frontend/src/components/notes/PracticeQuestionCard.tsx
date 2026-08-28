"use client";

import { useState } from "react";
import MathRenderer from "@/components/MathRenderer";
import type { PracticeQuestion } from "@/lib/notesTypes";
import StickyNote from "./StickyNote";

export default function PracticeQuestionCard({
  question,
  label,
  color = "blue",
}: {
  question: PracticeQuestion;
  label: string;
  color?: "blue" | "pink";
}) {
  const [revealed, setRevealed] = useState(false);

  return (
    <StickyNote color={color} tilt={color === "pink" ? "right" : "left"}>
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

      {revealed && (
        <div className="mt-3 rounded-lg bg-white/90 p-3 text-notes-ink">
          <MathRenderer text={question.answer} />
        </div>
      )}

      {/* Always visible when printed, regardless of the on-screen toggle state. */}
      <div className="print-show mt-3 hidden rounded-lg bg-white p-3 text-notes-ink">
        <MathRenderer text={question.answer} />
      </div>
    </StickyNote>
  );
}
