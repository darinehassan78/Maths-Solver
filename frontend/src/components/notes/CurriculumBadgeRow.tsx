export default function CurriculumBadgeRow({
  curriculum,
  level,
  applicableCurricula,
  difficulty,
  verified,
}: {
  curriculum: string;
  level: string;
  applicableCurricula: string[];
  difficulty: string;
  verified: boolean;
}) {
  // The notes are written/pitched at one curriculum+level, but the same
  // topic is often on several other syllabuses too — show that primary
  // one distinctly, then every other curriculum this topic also applies
  // to, so a student on a different syllabus can tell at a glance this
  // page is still relevant to them.
  const otherCurricula = applicableCurricula.filter((c) => c !== curriculum);
  // IB curriculum names already end in "SL"/"HL" (e.g. "IB Mathematics AA
  // HL") — only append level separately when it isn't already part of the
  // name, so it doesn't show up twice.
  const showLevelSeparately = level && !curriculum.toLowerCase().endsWith(level.toLowerCase());

  return (
    <div className="flex flex-col gap-2 print-hide">
      <div className="flex flex-wrap items-center gap-2">
        <Badge tone="primary">
          {curriculum}
          {showLevelSeparately ? ` ${level}` : ""}
        </Badge>
        <Badge>{difficulty}</Badge>
        {verified ? (
          <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs font-bold text-emerald-800">
            ✓ Verified
          </span>
        ) : (
          <span className="rounded-full bg-amber-100 px-3 py-1 text-xs font-bold text-amber-800">
            ⚠ Not yet verified
          </span>
        )}
      </div>

      {otherCurricula.length > 0 && (
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs font-semibold text-slate-500">Also on the syllabus for:</span>
          {otherCurricula.map((c) => (
            <Badge key={c}>{c}</Badge>
          ))}
        </div>
      )}
    </div>
  );
}

function Badge({ children, tone = "default" }: { children: React.ReactNode; tone?: "default" | "primary" }) {
  const toneClasses = tone === "primary" ? "bg-notes-magenta text-white" : "bg-notes-ink text-white";
  return <span className={`rounded-full px-3 py-1 text-xs font-bold ${toneClasses}`}>{children}</span>;
}
