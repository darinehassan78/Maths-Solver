import MathRenderer from "@/components/MathRenderer";
import { BulbDoodle } from "./Doodle";
import StickyNote from "./StickyNote";

export default function ExamTipCard({ tips, calculatorGuidance }: { tips: string[]; calculatorGuidance?: string | null }) {
  return (
    <StickyNote color="lime" tilt="right" breakable>
      <div className="keep-with-next mb-2 flex items-center gap-2">
        <BulbDoodle className="h-6 w-6 shrink-0" />
        <span className="notes-heading text-xl">Exam tips</span>
      </div>
      <ul className="flex flex-col gap-2">
        {tips.map((t, i) => (
          <li key={i} className="avoid-break flex gap-2 text-sm leading-snug">
            <span aria-hidden>★</span>
            <span>
              <MathRenderer text={t} />
            </span>
          </li>
        ))}
      </ul>
      {calculatorGuidance && (
        <div className="avoid-break mt-3 rounded-lg bg-white/60 p-3 text-sm">
          <p className="mb-1 text-xs font-bold uppercase tracking-wide text-notes-ink/70">
            Calculator guidance
          </p>
          <MathRenderer text={calculatorGuidance} />
        </div>
      )}
    </StickyNote>
  );
}
