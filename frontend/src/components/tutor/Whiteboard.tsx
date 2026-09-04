"use client";

import { useEffect, useState } from "react";
import MathRenderer from "@/components/MathRenderer";
import type { WhiteboardBlock } from "@/lib/tutorTypes";

// Each new block fades/slides in on mount rather than appearing instantly —
// this is what makes the board read as "Ada writing as she talks" instead
// of a static dump. Purely a CSS transition on mount, no animation library.
function AnimatedBlock({ children }: { children: React.ReactNode }) {
  const [shown, setShown] = useState(false);
  useEffect(() => {
    const id = requestAnimationFrame(() => setShown(true));
    return () => cancelAnimationFrame(id);
  }, []);
  return (
    <div
      className={`transition-all duration-500 ease-out ${
        shown ? "translate-y-0 opacity-100" : "translate-y-2 opacity-0"
      }`}
    >
      {children}
    </div>
  );
}

function Block({ block }: { block: WhiteboardBlock }) {
  if (block.kind === "equation") {
    return (
      <div className="rounded-lg border border-tutor-violet/20 bg-white px-4 py-3 shadow-sm">
        {block.label && (
          <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-tutor-violet">
            {block.label}
          </p>
        )}
        {block.latex && <MathRenderer text={block.latex} className="text-lg text-tutor-ink" />}
        {block.text && <p className="mt-1 text-sm text-slate-600">{block.text}</p>}
      </div>
    );
  }
  if (block.kind === "annotation") {
    return (
      <div className="rounded-md border-l-4 border-tutor-gold bg-tutor-gold/10 px-3 py-2">
        {block.label && (
          <p className="text-xs font-semibold uppercase tracking-wide text-tutor-gold">{block.label}</p>
        )}
        {block.latex && <MathRenderer text={block.latex} className="text-sm text-tutor-ink" />}
        {block.text && <p className="text-sm text-tutor-ink">{block.text}</p>}
      </div>
    );
  }
  return (
    <div className="rounded-md bg-slate-50 px-3 py-2 text-sm text-slate-700">
      {block.label && <p className="text-xs font-semibold uppercase tracking-wide text-slate-400">{block.label}</p>}
      {block.latex && <MathRenderer text={block.latex} />}
      {block.text && <p>{block.text}</p>}
    </div>
  );
}

export default function Whiteboard({ blocks }: { blocks: WhiteboardBlock[] }) {
  return (
    <div className="flex min-h-[24rem] flex-col gap-3 rounded-2xl border border-slate-200 bg-tutor-paper p-5 shadow-sm">
      {blocks.length === 0 ? (
        <div className="flex flex-1 items-center justify-center text-center text-sm text-slate-400">
          The whiteboard fills in as Ada teaches — nothing to show yet.
        </div>
      ) : (
        blocks.map((block) => (
          <AnimatedBlock key={block.id}>
            <Block block={block} />
          </AnimatedBlock>
        ))
      )}
    </div>
  );
}
