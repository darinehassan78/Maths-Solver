import type { StudentFeedback } from "@/lib/assessmentsTypes";

const STATUS_STYLES: Record<string, string> = {
  secure: "bg-emerald-100 text-emerald-800",
  needs_revision: "bg-amber-100 text-amber-800",
  prerequisite_gap: "bg-rose-100 text-rose-800",
};

export default function ResultsSummary({ feedback, onRestart }: { feedback: StudentFeedback; onRestart: () => void }) {
  return (
    <div className="rounded-2xl border border-assess-teal/15 bg-white p-6 shadow-sm">
      <div className="flex items-baseline justify-between">
        <h2 className="text-xl font-bold text-assess-ink">Your results</h2>
        <p className="text-2xl font-bold text-assess-teal">
          {feedback.score}/{feedback.total_marks}
          <span className="ml-2 text-sm font-semibold text-slate-500">({feedback.percentage}%)</span>
        </p>
      </div>

      <div className="mt-5 grid gap-4 sm:grid-cols-2">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-emerald-700">Strong areas</p>
          <ul className="mt-1 space-y-1 text-sm text-slate-700">
            {feedback.strong_areas.length ? feedback.strong_areas.map((a) => <li key={a}>✓ {a}</li>) : <li className="text-slate-400">None yet</li>}
          </ul>
        </div>
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-amber-700">Needs revision</p>
          <ul className="mt-1 space-y-1 text-sm text-slate-700">
            {feedback.needs_revision.length ? feedback.needs_revision.map((a) => <li key={a}>• {a}</li>) : <li className="text-slate-400">None — nice work</li>}
          </ul>
        </div>
      </div>

      {feedback.prerequisite_weaknesses.length > 0 && (
        <div className="mt-5 rounded-lg bg-rose-50 p-3">
          <p className="text-xs font-semibold uppercase tracking-wide text-rose-800">Prerequisite gaps detected</p>
          <ul className="mt-1 space-y-1 text-sm text-rose-900">
            {feedback.prerequisite_weaknesses.map((p) => (
              <li key={p}>⚠ {p}</li>
            ))}
          </ul>
        </div>
      )}

      {feedback.recommended_next_revision.length > 0 && (
        <div className="mt-5">
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Recommended next revision</p>
          <ol className="mt-1 space-y-1 text-sm text-slate-700">
            {feedback.recommended_next_revision.map((r, i) => (
              <li key={r}>
                {i + 1}. {r}
              </li>
            ))}
          </ol>
        </div>
      )}

      {feedback.diagnostic_findings.length > 0 && (
        <div className="mt-5 border-t border-slate-100 pt-4">
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Diagnostic breakdown</p>
          <div className="mt-2 flex flex-wrap gap-2">
            {feedback.diagnostic_findings.map((f) => (
              <span key={f.subtopic} className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${STATUS_STYLES[f.status]}`}>
                {f.subtopic}: {f.status.replace("_", " ")}
              </span>
            ))}
          </div>
        </div>
      )}

      <button
        type="button"
        onClick={onRestart}
        className="mt-6 rounded-lg bg-assess-teal px-4 py-2 text-sm font-semibold text-white hover:opacity-90"
      >
        Start another session
      </button>
    </div>
  );
}
