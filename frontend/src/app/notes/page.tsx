"use client";

import { useEffect, useMemo, useState } from "react";
import CurriculumSelector from "@/components/CurriculumSelector";
import NotesTopicTree from "@/components/notes/NotesTopicTree";
import { StarDoodle } from "@/components/notes/Doodle";
import { fetchMetaOptions } from "@/lib/api";
import { fetchAvailableNoteTopics } from "@/lib/notesApi";
import type { AvailableTopicSummary } from "@/lib/notesTypes";
import type { MetaOptions } from "@/lib/types";

export default function NotesLandingPage() {
  const [meta, setMeta] = useState<MetaOptions | null>(null);
  const [available, setAvailable] = useState<AvailableTopicSummary[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  const [curriculum, setCurriculum] = useState("IB Mathematics AA HL");
  const [level, setLevel] = useState("HL");

  useEffect(() => {
    Promise.all([fetchMetaOptions(), fetchAvailableNoteTopics()])
      .then(([metaOptions, availableTopics]) => {
        setMeta(metaOptions);
        setAvailable(availableTopics.topics);
        setCurriculum((c) => (metaOptions.curricula.includes(c) ? c : metaOptions.curricula[0]));
      })
      .catch(() => setError("Could not reach the notes backend. Is it running on the configured API URL?"));
  }, []);

  const pagesForCurriculum = useMemo(
    () => (available ?? []).filter((t) => t.applicable_curricula.includes(curriculum)),
    [available, curriculum]
  );
  const topicsStarted = useMemo(
    () => new Set(pagesForCurriculum.map((t) => t.topic)).size,
    [pagesForCurriculum]
  );

  return (
    <main className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8">
      <header>
        <div className="flex items-center gap-2 text-notes-magenta">
          <StarDoodle className="h-5 w-5" />
          <span className="text-xs font-bold uppercase tracking-widest">Meet Newton</span>
        </div>
        <h1 className="notes-heading mt-1 text-3xl text-notes-ink">Study Notes</h1>
        <p className="mt-1 text-sm text-slate-600">
          Colourful, exam-focused revision notes — pick your curriculum, then browse the topic
          tree below for pages built just for it.
        </p>
      </header>

      {error && (
        <div className="rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>
      )}

      {!error && !meta && (
        <div className="rounded-xl border border-slate-200 bg-white p-6 text-center text-sm text-slate-500">
          Loading topics…
        </div>
      )}

      {meta && (
        <section className="flex flex-col gap-4 rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
          <CurriculumSelector
            curricula={meta.curricula}
            curriculum={curriculum}
            level={level}
            onCurriculumChange={setCurriculum}
            onLevelChange={setLevel}
          />
        </section>
      )}

      {meta && (
        <div className="flex items-center justify-between px-1">
          <span className="notes-heading text-sm uppercase tracking-wide text-slate-400">
            Topic tree
          </span>
          <span className="text-xs font-medium text-slate-500">
            {pagesForCurriculum.length} {pagesForCurriculum.length === 1 ? "page" : "pages"} across{" "}
            {topicsStarted} {topicsStarted === 1 ? "topic" : "topics"} for {curriculum}
          </span>
        </div>
      )}

      {meta && (
        <NotesTopicTree topics={meta.topics} available={available ?? []} curriculum={curriculum} />
      )}
    </main>
  );
}
