"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import NotesPageTemplate from "@/components/notes/NotesPageTemplate";
import { fetchCoursePage } from "@/lib/notesApi";
import type { NoteContent } from "@/lib/notesTypes";

// One page of a textbook course (/notes/course?c=<course>&s=<slug>). Query
// params rather than a dynamic route so the .exe's static export needs no
// list of slugs at build time — new course pages work without a rebuild.
function CoursePage() {
  const params = useSearchParams();
  const courseId = params.get("c") ?? "";
  const slug = params.get("s") ?? "";
  const [content, setContent] = useState<NoteContent | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!courseId || !slug) {
      setError("No notes page was specified.");
      return;
    }
    fetchCoursePage(courseId, slug)
      .then(setContent)
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load these notes."));
  }, [courseId, slug]);

  if (error) {
    return (
      <main className="mx-auto max-w-3xl px-4 py-10">
        <div className="rounded-xl border border-red-200 bg-red-50 p-6 text-center text-sm text-red-700">
          <p className="font-semibold">Couldn&apos;t load this topic</p>
          <p className="mt-1">{error}</p>
          <Link href="/notes" className="mt-3 inline-block text-red-800 underline">
            Back to Study Notes
          </Link>
        </div>
      </main>
    );
  }

  if (!content) {
    return <main className="mx-auto max-w-3xl px-4 py-10 text-center text-sm text-slate-500">Loading notes…</main>;
  }

  return (
    <>
      <div className="mx-auto flex max-w-3xl items-center justify-between px-4 pt-2 print-hide">
        <Link href="/notes" className="text-sm font-medium text-notes-blue hover:underline">
          ← Back to Study Notes
        </Link>
        <button
          type="button"
          onClick={() => window.print()}
          className="rounded-full bg-notes-ink px-4 py-1.5 text-xs font-bold text-white hover:opacity-90"
        >
          Print / Save PDF
        </button>
      </div>
      <NotesPageTemplate content={content} />
    </>
  );
}

export default function CoursePageRoute() {
  return (
    <Suspense
      fallback={<main className="mx-auto max-w-3xl px-4 py-10 text-center text-sm text-slate-500">Loading notes…</main>}
    >
      <CoursePage />
    </Suspense>
  );
}
