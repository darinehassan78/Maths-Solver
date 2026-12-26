import MathRenderer from "@/components/MathRenderer";
import type { PracticeQuestion } from "@/lib/notesTypes";

// Print-only: the practice answers, together at the very end of the printed
// notes (like the answers page of a revision guide) instead of directly
// under each question, where they would give the question away.
export default function PrintedAnswers({ items }: { items: { label: string; question: PracticeQuestion }[] }) {
  return (
    <section className="print-show avoid-break hidden rounded-lg border border-slate-300 p-3 text-xs text-notes-ink">
      <p className="mb-1 font-bold uppercase tracking-wide text-slate-500">Answers</p>
      <ul className="flex flex-col gap-1">
        {items.map(({ label, question }) => (
          <li key={label} className="flex flex-wrap items-baseline gap-x-2">
            <span className="font-semibold">{label}:</span>
            <MathRenderer text={question.answer} />
          </li>
        ))}
      </ul>
    </section>
  );
}
