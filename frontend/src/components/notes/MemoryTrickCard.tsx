import MathRenderer from "@/components/MathRenderer";
import { BrainSparkDoodle } from "./Doodle";
import StickyNote from "./StickyNote";

export default function MemoryTrickCard({ trick }: { trick: string }) {
  return (
    <StickyNote color="purple" tilt="left">
      <div className="mb-2 flex items-center gap-2">
        <BrainSparkDoodle className="h-6 w-6 shrink-0" />
        <span className="notes-heading text-xl">Memory trick</span>
      </div>
      <p className="text-sm leading-relaxed">
        <MathRenderer text={trick} />
      </p>
    </StickyNote>
  );
}
