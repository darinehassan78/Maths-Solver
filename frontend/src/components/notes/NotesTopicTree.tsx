"use client";

import Link from "next/link";
import type { AvailableTopicSummary } from "@/lib/notesTypes";

// The student-facing curriculum -> topic -> subtopic tree on the notes
// landing page. One <details> per broad topic bucket (from
// curriculum_data.TOPICS, via meta.topics so ordering stays in sync with
// the backend's single source of truth) — topics with at least one
// subtopic built for the selected curriculum expand to show sticky-note
// cards; topics with none render as an inert "Coming soon" row instead of
// a dead end.
export default function NotesTopicTree({
  topics,
  available,
  curriculum,
}: {
  topics: string[];
  available: AvailableTopicSummary[];
  curriculum: string;
}) {
  return (
    <div className="flex flex-col gap-2.5">
      {topics.map((topic) => {
        const items = available.filter(
          (t) => t.topic === topic && t.applicable_curricula.includes(curriculum)
        );
        if (items.length === 0) {
          return (
            <div
              key={topic}
              className="flex items-center justify-between gap-3 rounded-xl border border-dashed border-slate-200 bg-white/50 px-4 py-3"
            >
              <span className="notes-heading text-lg text-slate-400">{topic}</span>
              <span className="text-xs font-medium uppercase tracking-wide text-slate-400">
                Coming soon
              </span>
            </div>
          );
        }
        return (
          <details
            key={topic}
            className="group rounded-xl border border-slate-200 bg-white shadow-sm transition open:shadow-md"
          >
            <summary className="flex cursor-pointer items-center justify-between gap-3 px-4 py-3">
              <span className="notes-heading text-lg text-notes-ink">{topic}</span>
              <span className="flex items-center gap-2.5">
                <span className="rounded-full bg-notes-blue/10 px-2.5 py-0.5 text-xs font-semibold text-notes-blue">
                  {items.length} {items.length === 1 ? "page" : "pages"}
                </span>
                <svg
                  viewBox="0 0 16 16"
                  className="h-3.5 w-3.5 text-slate-400 transition-transform duration-150 group-open:rotate-90"
                  fill="none"
                >
                  <path
                    d="M6 3.5L11 8l-5 4.5"
                    stroke="currentColor"
                    strokeWidth="1.6"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                </svg>
              </span>
            </summary>
            <div className="flex flex-col gap-3 px-4 pb-4 pt-1">
              {items.map((t, i) => (
                <Link
                  key={t.slug}
                  href={`/notes/${t.slug}`}
                  className={`sticky-note flex items-center justify-between gap-4 bg-notes-yellow p-4 text-notes-ink transition hover:brightness-95 ${
                    i % 2 === 0 ? "tilt-left" : "tilt-right"
                  }`}
                >
                  <div>
                    <p className="notes-heading text-xl">{t.topic_title}</p>
                    <p className="text-sm">
                      {t.curriculum} · {t.difficulty} difficulty · ✓ Verified
                    </p>
                  </div>
                  <span className="notes-heading text-xl">→</span>
                </Link>
              ))}
            </div>
          </details>
        );
      })}
    </div>
  );
}
