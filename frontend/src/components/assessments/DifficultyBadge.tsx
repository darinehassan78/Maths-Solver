const DIFFICULTY_STYLES: Record<number, string> = {
  1: "bg-emerald-100 text-emerald-800",
  2: "bg-sky-100 text-sky-800",
  3: "bg-amber-100 text-amber-800",
  4: "bg-orange-100 text-orange-800",
  5: "bg-rose-100 text-rose-800",
};

export default function DifficultyBadge({ difficulty, label }: { difficulty: number; label: string }) {
  return (
    <span
      className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-semibold ${
        DIFFICULTY_STYLES[difficulty] ?? "bg-slate-100 text-slate-700"
      }`}
    >
      {label}
    </span>
  );
}
