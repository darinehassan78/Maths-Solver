"use client";

import Link from "next/link";
import type { TextbookCourse } from "@/lib/notesTypes";
import { sectionColour } from "@/lib/sectionColours";

// A textbook course on the notes landing page: book -> chapter -> page,
// in the textbook's own order. Rendered as its own section ABOVE the
// shared topic tree (never merged into it) — these are Newton's
// generated drafts, not the finished, hand-verified library. Each book is
// colour-coded (its colour comes from the course manifest).

export default function TextbookCourseSection({ course }: { course: TextbookCourse }) {
  return (
    <section className="flex flex-col gap-3">
      <div className="flex flex-wrap items-baseline justify-between gap-2 px-1">
        <span className="notes-heading text-sm uppercase tracking-wide text-slate-400">
          Your course · chapter by chapter
        </span>
        <span className="text-xs font-medium text-slate-500">{course.title} · follows the textbooks</span>
      </div>

      {course.books.map((book, b) => {
        const c = sectionColour(book.colour);
        return (
        <details
          key={book.id}
          open={b === 0}
          className="group overflow-hidden rounded-xl border bg-white shadow-sm transition open:shadow-md"
          style={{ borderColor: c.line, borderLeft: `6px solid ${c.solid}` }}
        >
          <summary className="flex cursor-pointer items-center justify-between gap-3 px-4 py-3" style={{ backgroundColor: c.tint }}>
            <span>
              <span className="notes-heading text-lg" style={{ color: c.ink }}>{book.title}</span>
              <span className="ml-2 text-xs text-slate-500">{book.level}</span>
            </span>
            <svg
              viewBox="0 0 16 16"
              className="h-3.5 w-3.5 shrink-0 text-slate-400 transition-transform duration-150 group-open:rotate-90"
              fill="none"
            >
              <path d="M6 3.5L11 8l-5 4.5" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
          </summary>

          <div className="flex flex-col gap-4 px-4 pb-4 pt-3">
            {book.chapters.map((chapter) => (
              <div key={chapter.number} className="flex flex-col gap-2">
                <p className="notes-heading text-base" style={{ color: c.ink }}>
                  Chapter {chapter.number} · {chapter.title}
                </p>
                {chapter.pages.map((page) =>
                  page.available ? (
                    <Link
                      key={page.slug}
                      href={`/notes/course?c=${course.id}&s=${page.slug}`}
                      className="flex items-center justify-between gap-4 rounded-lg border px-4 py-3 text-notes-ink transition hover:brightness-95"
                      style={{ backgroundColor: c.tint, borderColor: c.line }}
                    >
                      <div>
                        <p className="notes-heading text-lg leading-tight">{page.title}</p>
                        <p className="text-xs text-slate-600">
                          Sections {page.sections}
                          {page.difficulty ? ` · ${page.difficulty} difficulty` : ""}
                        </p>
                      </div>
                      <span className="notes-heading text-xl">→</span>
                    </Link>
                  ) : (
                    <div
                      key={page.slug}
                      className="flex items-center justify-between gap-4 rounded-lg border border-dashed border-slate-200 px-4 py-3"
                    >
                      <div>
                        <p className="notes-heading text-lg leading-tight text-slate-400">{page.title}</p>
                        <p className="text-xs text-slate-400">Sections {page.sections}</p>
                      </div>
                      <span className="text-xs font-medium uppercase tracking-wide text-slate-400">Coming soon</span>
                    </div>
                  )
                )}
              </div>
            ))}
          </div>
        </details>
        );
      })}
    </section>
  );
}
