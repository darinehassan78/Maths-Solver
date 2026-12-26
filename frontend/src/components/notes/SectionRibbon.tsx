"use client";

import { useEffect, useState } from "react";
import { fetchSyllabus, fetchTextbookCourses } from "@/lib/notesApi";
import { sectionColour, type SectionColour } from "@/lib/sectionColours";

interface RibbonInfo {
  label: string;
  colour: SectionColour;
}

// The coloured band at the top of a notes page saying where it sits in the
// syllabus, e.g. "IB Mathematics AA SL · Topic 2 · Functions › Quadratics",
// in that section's colour (it prints too). The curriculum comes from the
// `from` query parameter the syllabus cards add; without one the page's
// general section is used. Textbook course pages show their book and chapter.
// Read from window.location (not useSearchParams) so the static .exe export
// needs no Suspense boundary on all sixty notes routes.
export default function SectionRibbon({ title }: { title?: string }) {
  const [info, setInfo] = useState<RibbonInfo | null>(null);

  // The page title becomes the file name when a student uses "Save as PDF",
  // so name it after the topic rather than the whole app.
  useEffect(() => {
    if (!title) return;
    const previous = document.title;
    document.title = `${title} – Study Notes`;
    return () => {
      document.title = previous;
    };
  }, [title]);

  useEffect(() => {
    let cancelled = false;
    const params = new URLSearchParams(window.location.search);
    const parts = window.location.pathname.replace(/\/+$/, "").replace(/\.html$/, "").split("/");
    const last = parts[parts.length - 1];
    const show = (next: RibbonInfo | null) => !cancelled && setInfo(next);

    if (last === "course") {
      const courseId = params.get("c");
      const slug = params.get("s");
      fetchTextbookCourses()
        .then(({ courses }) => {
          const course = courses.find((c) => c.id === courseId);
          for (const book of course?.books ?? []) {
            for (const chapter of book.chapters) {
              if (chapter.pages.some((p) => p.slug === slug)) {
                return show({
                  label: `${course!.title} · ${book.title} · Chapter ${chapter.number}: ${chapter.title}`,
                  colour: sectionColour(book.colour),
                });
              }
            }
          }
        })
        .catch(() => undefined);
      return () => {
        cancelled = true;
      };
    }

    const from = params.get("from");
    fetchSyllabus()
      .then((syllabus) => {
        const sections = from ? syllabus.curricula[from] : undefined;
        for (const section of sections ?? []) {
          for (const group of section.groups) {
            if (group.items.some((i) => i.slug === last)) {
              const isIB = from!.startsWith("IB ");
              const numbered = section.number > 0 ? `${isIB ? "Topic" : "Section"} ${section.number} · ` : "";
              const groupPart = group.title !== section.title ? ` › ${group.title}` : "";
              return show({
                label: `${from} · ${numbered}${section.title}${groupPart}`,
                colour: sectionColour(section.colour),
              });
            }
          }
        }
        const fallback = syllabus.page_sections[last];
        if (fallback) show({ label: fallback.title, colour: sectionColour(fallback.colour) });
      })
      .catch(() => undefined);
    return () => {
      cancelled = true;
    };
  }, []);

  if (!info) return null;
  return (
    <div
      className="section-ribbon flex items-center gap-2 rounded-lg px-3 py-1.5 text-xs font-bold uppercase tracking-wide text-white"
      style={{ backgroundColor: info.colour.solid }}
    >
      <span className="inline-block h-2 w-2 shrink-0 rounded-full bg-white/80" />
      <span>{info.label}</span>
    </div>
  );
}
