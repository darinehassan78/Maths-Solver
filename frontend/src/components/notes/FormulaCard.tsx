import MathRenderer from "@/components/MathRenderer";
import StickyNote from "./StickyNote";

export default function FormulaCard({ formulas }: { formulas: string[] }) {
  return (
    <StickyNote color="paper" breakable className="border-2 border-dashed border-notes-blue/40">
      <ul className="flex flex-col gap-4">
        {formulas.map((f, i) => (
          <li key={i} className="highlight-box avoid-break text-lg">
            <MathRenderer text={f} />
          </li>
        ))}
      </ul>
    </StickyNote>
  );
}
