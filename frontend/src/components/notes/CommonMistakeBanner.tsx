import MathRenderer from "@/components/MathRenderer";
import { WarningDoodle } from "./Doodle";
import StickyNote from "./StickyNote";

export default function CommonMistakeBanner({ mistakes }: { mistakes: string[] }) {
  return (
    <StickyNote color="orange" tilt="left" breakable>
      <div className="keep-with-next mb-2 flex items-center gap-2">
        <WarningDoodle className="h-6 w-6 shrink-0" />
        <span className="notes-heading text-xl">Watch out!</span>
      </div>
      <ul className="flex flex-col gap-2">
        {mistakes.map((m, i) => (
          <li key={i} className="avoid-break flex gap-2 text-sm leading-snug">
            <span aria-hidden>✗</span>
            <span>
              <MathRenderer text={m} />
            </span>
          </li>
        ))}
      </ul>
    </StickyNote>
  );
}
