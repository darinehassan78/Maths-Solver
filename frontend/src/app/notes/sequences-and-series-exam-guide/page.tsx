"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import MethodsGuideTemplate from "@/components/notes/MethodsGuideTemplate";
import { fetchMethodsGuide } from "@/lib/notesApi";
import type { MethodsGuideContent } from "@/lib/notesTypes";

export default function SequencesAndSeriesExamGuidePage() {
  const [content, setContent] = useState<MethodsGuideContent | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchMethodsGuide("sequences-and-series-exam-guide")
      .then(setContent)
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load this guide."));
  }, []);

  if (error) {
    return (
      <main className="mx-auto max-w-3xl px-4 py-10">
        <div className="rounded-xl border border-red-200 bg-red-50 p-6 text-center text-sm text-red-700">
          <p className="font-semibold">Couldn&apos;t load this guide</p>
          <p className="mt-1">{error}</p>
          <Link href="/notes" className="mt-3 inline-block text-red-800 underline">
            Back to Study Notes
          </Link>
        </div>
      </main>
    );
  }

  if (!content) {
    return (
      <main className="mx-auto max-w-3xl px-4 py-10 text-center text-sm text-slate-500">
        Loading notes…
      </main>
    );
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
      <MethodsGuideTemplate content={content} />
    </>
  );
}
