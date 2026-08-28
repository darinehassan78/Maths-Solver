"use client";

import { useState } from "react";
import type { SolutionStep } from "@/lib/types";
import MathRenderer from "./MathRenderer";

export default function StepCard({ step }: { step: SolutionStep }) {
  const [open, setOpen] = useState(true);

  return (
    <div className="rounded-lg border border-slate-200 bg-white">
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        className="flex w-full items-center justify-between gap-2 px-4 py-2 text-left"
      >
        <span className="text-sm font-semibold text-slate-800">Step {step.step_number}</span>
        <span className="text-xs text-slate-400">{open ? "Collapse ▲" : "Expand ▼"}</span>
      </button>
      {open && (
        <div className="border-t border-slate-100 px-4 py-3 text-sm">
          <MathRenderer text={step.work} className="block text-slate-900" />
          {step.explanation && (
            <p className="mt-2 text-slate-600">
              <MathRenderer text={step.explanation} />
            </p>
          )}
        </div>
      )}
    </div>
  );
}
