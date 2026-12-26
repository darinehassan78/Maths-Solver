import MathRenderer from "@/components/MathRenderer";
import type { WorkedExample } from "@/lib/notesTypes";
import { PencilDoodle } from "./Doodle";
import StickyNote from "./StickyNote";

export default function WorkedExampleCard({ example }: { example: WorkedExample }) {
  return (
    <StickyNote color="paper" breakable={!example.print_keep_together} className="border-2 border-notes-ink/10">
      <div className="avoid-break keep-with-next mb-4 flex items-start gap-2">
        <PencilDoodle className="mt-1 h-5 w-5 shrink-0 text-notes-orange" />
        <p className="text-base font-medium text-notes-ink">
          <MathRenderer text={example.prompt} />
        </p>
      </div>

      <ol className="flex flex-col gap-3">
        {example.steps.map((step) => (
          <li key={step.step_number} className="avoid-break rounded-lg bg-notes-blue/5 p-3">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wide text-notes-blue">
              <span className="flex h-5 w-5 items-center justify-center rounded-full bg-notes-blue text-white">
                {step.step_number}
              </span>
              Step {step.step_number}
            </div>
            <div className="mt-1 text-base text-notes-ink">
              <MathRenderer text={step.work} />
            </div>
            <p className="mt-1 text-sm text-slate-600">
              <MathRenderer text={step.explanation} />
            </p>
          </li>
        ))}
      </ol>

      <div className="highlight-box avoid-break mt-4 inline-block text-lg font-semibold">
        <MathRenderer text={example.result} />
      </div>
    </StickyNote>
  );
}
