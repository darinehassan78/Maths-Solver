"use client";

import Link from "next/link";
import type { SyllabusSection } from "@/lib/notesTypes";
import { sectionColour } from "@/lib/sectionColours";

// The notes library for one curriculum in syllabus order: numbered,
// colour-coded sections (e.g. IB: 1 Number and Algebra, 2 Functions, ...),
// each split into groups of page cards in teaching order. Planned syllabus
// topics with no page yet show as faded "coming soon" cards so the whole
// course is visible. Order and colours come from app/content/syllabus.py.
export default function SyllabusTree({
  sections,
  curriculum,
}: {
  sections: SyllabusSection[];
  curriculum: string;
}) {
  return (
    <div className="flex flex-col gap-3">
      {sections.map((section, s) => {
        const c = sectionColour(section.colour);
        const items = section.groups.flatMap((g) => g.items);
        const ready = items.filter((i) => i.available).length;
        const planned = items.length - ready;
        return (
          <details
            key={section.number}
            open={s === 0}
            className="group overflow-hidden rounded-xl border bg-white shadow-sm transition open:shadow-md"
            style={{ borderColor: c.line, borderLeft: `6px solid ${c.solid}` }}
          >
            <summary className="flex cursor-pointer items-center justify-between gap-3 px-4 py-3" style={{ backgroundColor: c.tint }}>
              <span className="flex items-center gap-3">
                <span
                  className="notes-heading flex h-8 w-8 shrink-0 items-center justify-center rounded-full text-base text-white"
                  style={{ backgroundColor: c.solid }}
                >
                  {section.number}
                </span>
                <span className="notes-heading text-lg leading-tight" style={{ color: c.ink }}>
                  {section.title}
                </span>
              </span>
              <span className="flex items-center gap-2.5">
                <span className="whitespace-nowrap rounded-full bg-white px-2.5 py-0.5 text-xs font-semibold" style={{ color: c.ink }}>
                  {ready} {ready === 1 ? "page" : "pages"}
                  {planned > 0 && <span className="font-normal text-slate-500"> · {planned} soon</span>}
                </span>
                <svg
                  viewBox="0 0 16 16"
                  className="h-3.5 w-3.5 shrink-0 text-slate-500 transition-transform duration-150 group-open:rotate-90"
                  fill="none"
                >
                  <path d="M6 3.5L11 8l-5 4.5" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" />
                </svg>
              </span>
            </summary>

            <div className="flex flex-col gap-4 px-4 pb-4 pt-3">
              {section.groups.map((group, g) => (
                <div key={group.title} className="flex flex-col gap-2">
                  {(section.groups.length > 1 || group.title !== section.title) && (
                    <p className="notes-heading text-base" style={{ color: c.ink }}>
                      {section.number > 0 ? `${section.number}.${g + 1} ` : ""}
                      {group.title}
                    </p>
                  )}
                  <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
                    {group.items.map((item) =>
                      item.available && item.href ? (
                        <Link
                          key={item.href}
                          href={`${item.href}${item.href.includes("?") ? "&" : "?"}from=${encodeURIComponent(curriculum)}`}
                          className="flex items-center justify-between gap-3 rounded-lg border px-3 py-2.5 text-notes-ink transition hover:brightness-95"
                          style={{ backgroundColor: c.tint, borderColor: c.line }}
                        >
                          <span className="min-w-0">
                            <span className="notes-heading block text-base leading-tight">{item.title}</span>
                            <span className="text-xs text-slate-600">
                              {item.kind === "guide"
                                ? "Methods guide · ✓ Verified"
                                : item.kind === "course"
                                  ? `Textbook course · ${item.difficulty} difficulty`
                                  : `${item.difficulty} difficulty · ✓ Verified`}
                            </span>
                          </span>
                          <span className="notes-heading text-lg" style={{ color: c.solid }}>
                            →
                          </span>
                        </Link>
                      ) : (
                        <div
                          key={item.title}
                          className="flex items-center justify-between gap-3 rounded-lg border border-dashed px-3 py-2.5"
                          style={{ borderColor: c.line }}
                        >
                          <span className="notes-heading text-base leading-tight text-slate-400">{item.title}</span>
                          <span className="shrink-0 text-[10px] font-semibold uppercase tracking-wide text-slate-400">Coming soon</span>
                        </div>
                      )
                    )}
                  </div>
                </div>
              ))}
            </div>
          </details>
        );
      })}
    </div>
  );
}
