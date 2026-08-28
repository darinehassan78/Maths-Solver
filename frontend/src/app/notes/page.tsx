"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import CurriculumSelector from "@/components/CurriculumSelector";
import TopicSelector from "@/components/TopicSelector";
import { StarDoodle } from "@/components/notes/Doodle";
import { fetchMetaOptions } from "@/lib/api";
import { fetchAvailableNoteTopics } from "@/lib/notesApi";
import type { MetaOptions } from "@/lib/types";

// One static sample exists so far: Completing the Square, under Quadratics,
// for IB Mathematics AA HL. Selecting anything else shows an honest "not
// ready yet" empty state rather than a broken link — more topics are added
// here only once generated, verified, and approved (see backend
// app/api/routes/notes.py).
const SAMPLE_TOPIC = "Quadratics";
const SAMPLE_SLUG = "completing-the-square";

export default function NotesLandingPage() {
  const [meta, setMeta] = useState<MetaOptions | null>(null);
  const [availableSlugs, setAvailableSlugs] = useState<string[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  const [curriculum, setCurriculum] = useState("IB Mathematics AA HL");
  const [level, setLevel] = useState("HL");
  const [topic, setTopic] = useState(SAMPLE_TOPIC);

  useEffect(() => {
    Promise.all([fetchMetaOptions(), fetchAvailableNoteTopics()])
      .then(([metaOptions, available]) => {
        setMeta(metaOptions);
        setAvailableSlugs(available.slugs);
        setCurriculum((c) => (metaOptions.curricula.includes(c) ? c : metaOptions.curricula[0]));
      })
      .catch(() => setError("Could not reach the notes backend. Is it running on the configured API URL?"));
  }, []);

  const sampleIsAvailable = topic === SAMPLE_TOPIC && (availableSlugs?.includes(SAMPLE_SLUG) ?? false);

  return (
    <main className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8">
      <header>
        <div className="flex items-center gap-2 text-notes-magenta">
          <StarDoodle className="h-5 w-5" />
          <span className="text-xs font-bold uppercase tracking-widest">Maths Notes Creator</span>
        </div>
        <h1 className="notes-heading mt-1 text-3xl text-notes-ink">Study Notes</h1>
        <p className="mt-1 text-sm text-slate-600">
          Colourful, exam-focused revision notes — pick a curriculum, level and topic.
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
          <TopicSelector topics={meta.topics} topic={topic} onChange={setTopic} />
        </section>
      )}

      {meta &&
        (sampleIsAvailable ? (
          <Link
            href={`/notes/${SAMPLE_SLUG}`}
            className="sticky-note tilt-left flex items-center justify-between gap-4 bg-notes-yellow p-5 text-notes-ink transition hover:brightness-95"
          >
            <div>
              <p className="notes-heading text-2xl">Completing the Square</p>
              <p className="text-sm">IB Mathematics AA HL · Standard difficulty · ✓ Verified</p>
            </div>
            <span className="notes-heading text-2xl">→</span>
          </Link>
        ) : (
          <div className="rounded-xl border-2 border-dashed border-slate-300 bg-white p-8 text-center">
            <p className="notes-heading text-2xl text-slate-400">Coming soon</p>
            <p className="mt-2 text-sm text-slate-500">
              Notes for <span className="font-semibold">{topic}</span> aren&apos;t ready yet. Right
              now there&apos;s one sample topic live:{" "}
              <button
                type="button"
                onClick={() => setTopic(SAMPLE_TOPIC)}
                className="font-semibold text-notes-blue hover:underline"
              >
                Completing the Square
              </button>
              .
            </p>
          </div>
        ))}
    </main>
  );
}
