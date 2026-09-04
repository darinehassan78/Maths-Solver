import Link from "next/link";
import MathRenderer from "@/components/MathRenderer";
import type { MethodEntry } from "@/lib/notesTypes";
import { WarningDoodle } from "./Doodle";
import StickyNote from "./StickyNote";
import WorkedExampleCard from "./WorkedExampleCard";

// One method inside a MethodsGuideContent (see backend MethodEntry) — a
// self-contained card, several of which sit on one "toolkit" page together.
export default function MethodCard({ method }: { method: MethodEntry }) {
  return (
    <StickyNote color="paper" className="border-2 border-notes-ink/10">
      <h3 className="notes-heading text-2xl text-notes-ink">{method.name}</h3>

      <p className="mt-2 rounded-lg bg-notes-lime/15 p-3 text-sm text-notes-ink">
        <span className="font-bold uppercase tracking-wide text-notes-lime/90">Use when: </span>
        <MathRenderer text={method.when_to_use} />
      </p>

      {method.formula && (
        <div className="highlight-box mt-3 text-base">
          <MathRenderer text={method.formula} />
        </div>
      )}

      <div className="mt-4">
        <WorkedExampleCard example={method.mini_example} />
      </div>

      <div className="mt-3 flex items-start gap-2 rounded-lg bg-red-50 p-3 text-sm text-red-800">
        <WarningDoodle className="mt-0.5 h-4 w-4 shrink-0" />
        <p>
          <MathRenderer text={method.common_pitfall} />
        </p>
      </div>

      {method.see_also_slug && (
        <Link
          href={`/notes/${method.see_also_slug}`}
          className="print-hide mt-3 inline-block text-sm font-bold text-notes-blue hover:underline"
        >
          Full walkthrough →
        </Link>
      )}
    </StickyNote>
  );
}
