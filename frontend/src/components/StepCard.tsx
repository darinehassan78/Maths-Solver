"use client";

import { useState } from "react";
import type { SolutionStep } from "@/lib/types";
import MathRenderer from "./MathRenderer";

// Each step gets its own colour (cycling), the same bold palette as the study
// notes, so students can follow the working one coloured block at a time.
const STEP_COLOURS = [
  { solid: "#1e6bff", tint: "#eef4ff" }, // notes blue
  { solid: "#8b5cf6", tint: "#f4f0ff" }, // notes purple
  { solid: "#ff7a29", tint: "#fff3eb" }, // notes orange
  { solid: "#d6006f", tint: "#fff0f7" }, // notes magenta
  { solid: "#0f9d58", tint: "#ecf9f1" }, // green
] as const;

export default function StepCard({ step, index = 0 }: { step: SolutionStep; index?: number }) {
  const [open, setOpen] = useState(true);
  const c = STEP_COLOURS[index % STEP_COLOURS.length];

  return (
    <div
      className="overflow-hidden rounded-xl border bg-white shadow-sm"
      style={{ borderColor: `${c.solid}40`, borderLeft: `6px solid ${c.solid}` }}
    >
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        className="flex w-full items-center justify-between gap-2 px-4 py-2 text-left"
        style={{ backgroundColor: c.tint }}
      >
        <span className="flex items-center gap-2">
          <span
            className="flex h-7 w-7 shrink-0 items-center justify-center rounded-full text-sm font-bold text-white"
            style={{ backgroundColor: c.solid }}
          >
            {step.step_number}
          </span>
          <span className="notes-heading text-lg" style={{ color: c.solid }}>
            Step {step.step_number}
          </span>
        </span>
        <span className="text-xs text-slate-400">{open ? "Hide ▲" : "Show ▼"}</span>
      </button>
      {open && (
        <div className="px-4 py-3">
          <div className="text-base leading-relaxed text-notes-ink">
            <MathRenderer text={step.work} className="block" />
          </div>
          {step.explanation && (
            <div className="mt-3 flex gap-2 rounded-lg bg-slate-50 px-3 py-2 text-sm text-slate-600">
              <span aria-hidden className="shrink-0">💬</span>
              <span>
                <MathRenderer text={step.explanation} />
              </span>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
