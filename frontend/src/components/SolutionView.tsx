"use client";

import type { SolveResponse } from "@/lib/types";
import CollapsibleSection from "./CollapsibleSection";
import MathRenderer from "./MathRenderer";
import StepCard from "./StepCard";

export default function SolutionView({ solution }: { solution: SolveResponse }) {
  const { classification, verification } = solution;

  return (
    <div className="flex flex-col gap-4">
      <div className="flex flex-wrap items-center gap-2">
        <Badge>{classification.topic}</Badge>
        {classification.subtopic && <Badge>{classification.subtopic}</Badge>}
        <Badge>{classification.curriculum}</Badge>
        {classification.level && <Badge>{classification.level}</Badge>}
        <Badge tone="neutral">{classification.difficulty}</Badge>
        {solution.command_term && <Badge tone="neutral">Command term: {solution.command_term}</Badge>}
        {verification.is_correct ? (
          <Badge tone="success">✓ Verified</Badge>
        ) : (
          <Badge tone="warning">⚠ Verification flagged an issue</Badge>
        )}
        {verification.revised && <Badge tone="neutral">Revised after verification</Badge>}
      </div>

      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
        <InfoBlock label="Given">
          <MathRenderer text={solution.given} />
        </InfoBlock>
        <InfoBlock label="Find">
          <MathRenderer text={solution.find} />
        </InfoBlock>
      </div>

      <InfoBlock label="Method">
        <p className="font-medium">
          <MathRenderer text={solution.method_chosen} />
        </p>
        <p className="mt-1 text-slate-600">
          <MathRenderer text={solution.method_rationale} />
        </p>
      </InfoBlock>

      {solution.steps.length > 0 && (
        <div className="flex flex-col gap-2">
          <span className="text-sm font-semibold text-slate-800">Working</span>
          {solution.steps.map((step) => (
            <StepCard key={step.step_number} step={step} />
          ))}
        </div>
      )}

      {solution.calculation_check && (
        <CollapsibleSection title="Calculation check">
          <MathRenderer text={solution.calculation_check} />
        </CollapsibleSection>
      )}

      <div className="rounded-lg border-2 border-brand-600 bg-brand-50 px-4 py-3">
        <p className="text-xs font-semibold uppercase tracking-wide text-brand-700">Final answer</p>
        <div className="mt-1 text-lg font-semibold text-brand-900">
          <MathRenderer text={solution.final_answer} />
        </div>
      </div>

      {!verification.is_correct && (
        <div className="rounded-lg border border-amber-300 bg-amber-50 px-4 py-3 text-sm text-amber-900">
          <p className="font-semibold">Verification notes</p>
          <ul className="mt-1 list-disc pl-5">
            {verification.issues.map((issue, i) => (
              <li key={i}>{issue}</li>
            ))}
          </ul>
          {verification.corrected_final_answer && (
            <p className="mt-1">
              Independently re-derived answer: <MathRenderer text={verification.corrected_final_answer} />
            </p>
          )}
        </div>
      )}

      <CollapsibleSection title="Why this method works">
        <MathRenderer text={solution.why_method_works} />
      </CollapsibleSection>

      {solution.alternative_methods.length > 0 && (
        <CollapsibleSection title="Alternative methods">
          <ul className="list-disc pl-5">
            {solution.alternative_methods.map((m, i) => (
              <li key={i}>
                <MathRenderer text={m} />
              </li>
            ))}
          </ul>
        </CollapsibleSection>
      )}

      {solution.calculator_notes && (
        <CollapsibleSection title="Graphing calculator (Casio fx-CG50)">
          <MathRenderer text={solution.calculator_notes} />
        </CollapsibleSection>
      )}

      {solution.uncertainty_notes && (
        <div className="rounded-lg border border-amber-300 bg-amber-50 px-4 py-3 text-sm text-amber-900">
          <p className="font-semibold">Uncertainty flagged by the tutor</p>
          <MathRenderer text={solution.uncertainty_notes} />
        </div>
      )}

      {solution.knowledge_citations.length > 0 && (
        <CollapsibleSection title="Sources consulted">
          <ul className="list-disc pl-5">
            {solution.knowledge_citations.map((c, i) => (
              <li key={i}>
                <a href={c.source_url} target="_blank" rel="noreferrer" className="text-brand-600 hover:underline">
                  {c.source_title}
                </a>{" "}
                <span className="text-xs text-slate-400">(match {Math.round(c.similarity * 100)}%)</span>
              </li>
            ))}
          </ul>
        </CollapsibleSection>
      )}
    </div>
  );
}

function InfoBlock({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div className="rounded-lg border border-slate-200 bg-white px-4 py-3 text-sm">
      <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-slate-500">{label}</p>
      <div className="text-slate-800">{children}</div>
    </div>
  );
}

function Badge({ children, tone = "brand" }: { children: React.ReactNode; tone?: "brand" | "success" | "warning" | "neutral" }) {
  const toneClasses = {
    brand: "bg-brand-100 text-brand-800",
    success: "bg-emerald-100 text-emerald-800",
    warning: "bg-amber-100 text-amber-800",
    neutral: "bg-slate-100 text-slate-700",
  } as const;
  return <span className={`rounded-full px-2.5 py-0.5 text-xs font-medium ${toneClasses[tone]}`}>{children}</span>;
}
