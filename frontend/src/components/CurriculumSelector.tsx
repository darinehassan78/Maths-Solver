"use client";

const IB_LEVELS = ["SL", "HL"];

export default function CurriculumSelector({
  curricula,
  curriculum,
  level,
  onCurriculumChange,
  onLevelChange,
}: {
  curricula: string[];
  curriculum: string;
  level: string;
  onCurriculumChange: (value: string) => void;
  onLevelChange: (value: string) => void;
}) {
  const isIB = curriculum.startsWith("IB Mathematics");

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <label className="flex flex-col gap-1">
        <span className="text-sm font-medium text-slate-700">Curriculum</span>
        <select
          className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-brand-500 focus:outline-none focus:ring-2 focus:ring-brand-200"
          value={curriculum}
          onChange={(e) => onCurriculumChange(e.target.value)}
        >
          {curricula.map((c) => (
            <option key={c} value={c}>
              {c}
            </option>
          ))}
        </select>
      </label>

      <label className="flex flex-col gap-1">
        <span className="text-sm font-medium text-slate-700">Level</span>
        {isIB ? (
          <select
            className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-brand-500 focus:outline-none focus:ring-2 focus:ring-brand-200"
            value={level || "SL"}
            onChange={(e) => onLevelChange(e.target.value)}
          >
            {IB_LEVELS.map((l) => (
              <option key={l} value={l}>
                {l}
              </option>
            ))}
          </select>
        ) : (
          <input
            className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-brand-500 focus:outline-none focus:ring-2 focus:ring-brand-200"
            placeholder="e.g. Year 11, Grade 12 (optional)"
            value={level}
            onChange={(e) => onLevelChange(e.target.value)}
          />
        )}
      </label>
    </div>
  );
}
