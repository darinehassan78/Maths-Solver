"use client";

import ComingSoon from "@/components/ComingSoon";
import { ADA_ENABLED } from "@/lib/features";

import { useEffect, useState } from "react";
import { ApiError, fetchMetaOptions } from "@/lib/api";
import { fetchAvailableNoteTopics } from "@/lib/notesApi";
import type { AvailableTopicSummary, NoteContent } from "@/lib/notesTypes";
import type { ImageInput, MetaOptions, SolveResponse } from "@/lib/types";
import { fetchTutorGreeting, sendTutorMessage } from "@/lib/tutorApi";
import type { TurnIntent, TutorMode, TutorTurn, WhiteboardBlock } from "@/lib/tutorTypes";
import { fetchCurriculumMap } from "@/lib/assessmentsApi";
import type { Question as RevisionQuestion, VerifiedCurriculumTree } from "@/lib/assessmentsTypes";
import CurriculumSelector from "@/components/CurriculumSelector";
import Whiteboard from "@/components/tutor/Whiteboard";
import AvatarPanel from "@/components/tutor/AvatarPanel";
import ChatPanel from "@/components/tutor/ChatPanel";
import ModeSelector from "@/components/tutor/ModeSelector";

type Composer = "new_problem" | "teach_topic" | "revision" | null;

// The verified curriculum map only has ONE fully-verified combination right
// now (Edexcel IGCSE Mathematics A, Year 10, Higher — see backend
// app/assessments/curriculum_map.py's own docstring), so this mirrors
// tutor_service.py's _REVISION_YEAR_GRADE/_REVISION_COURSE exactly: the
// revision-quiz topic picker only ever has choices when that's what's
// selected, and start_revision only ever targets that combination.
const REVISION_YEAR_GRADE = "Year 10";
const REVISION_COURSE = "Higher";

export default function Page() {
  return ADA_ENABLED ? <TutorPage /> : <ComingSoon name="Ada" />;
}

function TutorPage() {
  const [meta, setMeta] = useState<MetaOptions | null>(null);
  const [availableTopics, setAvailableTopics] = useState<AvailableTopicSummary[]>([]);
  const [curriculum, setCurriculum] = useState("IB Mathematics AA SL");
  const [level, setLevel] = useState("SL");
  const [curriculumTree, setCurriculumTree] = useState<VerifiedCurriculumTree | null>(null);

  const [conversation, setConversation] = useState<TutorTurn[]>([]);
  const [whiteboard, setWhiteboard] = useState<WhiteboardBlock[]>([]);
  const [activeProblem, setActiveProblem] = useState<SolveResponse | null>(null);
  const [activeNotes, setActiveNotes] = useState<NoteContent | null>(null);
  const [activeQuestion, setActiveQuestion] = useState<RevisionQuestion | null>(null);
  const [revealedStepIndex, setRevealedStepIndex] = useState(0);
  const [mode, setMode] = useState<TutorMode>("guided");
  const [quickReplies, setQuickReplies] = useState<string[]>([]);
  const [lastSpeech, setLastSpeech] = useState<string | null>(null);
  const [composer, setComposer] = useState<Composer>(null);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([fetchMetaOptions(), fetchAvailableNoteTopics(), fetchTutorGreeting()])
      .then(([metaOptions, topics, greeting]) => {
        setMeta(metaOptions);
        setAvailableTopics(topics.topics);
        setCurriculum((c) => (metaOptions.curricula.includes(c) ? c : metaOptions.curricula[0]));
        setConversation([{ role: "tutor", text: greeting.speech }]);
        setQuickReplies(greeting.quick_replies);
        setLastSpeech(greeting.speech);
      })
      .catch(() => setError("Could not reach the tutor backend. Is it running on the configured API URL?"));
    // Best-effort: the revision-quiz composer just has no topics to offer
    // (and quietly stays hidden) if this fails, rather than blocking the
    // rest of the tutor page over a feature that's optional today.
    fetchCurriculumMap()
      .then(setCurriculumTree)
      .catch(() => {});
  }, []);

  const revisionTopics =
    curriculumTree?.[curriculum]?.years?.[REVISION_YEAR_GRADE]?.courses?.[REVISION_COURSE]?.topics ?? {};

  async function postTurn(opts: {
    studentMessage: string;
    turnIntent: TurnIntent;
    image?: ImageInput | null;
    notesSlug?: string | null;
    topic?: string | null;
    subtopic?: string | null;
    modeOverride?: TutorMode;
  }) {
    setError(null);
    if (opts.studentMessage) {
      setConversation((c) => [...c, { role: "student", text: opts.studentMessage }]);
    }
    setLoading(true);
    try {
      // modeOverride exists because setMode() below (for start_revision) is
      // async — reading the `mode` state here would still see the value
      // from before that update on this same call.
      const response = await sendTutorMessage({
        conversation,
        student_message: opts.studentMessage,
        image: opts.image ?? null,
        curriculum,
        level,
        mode: opts.modeOverride ?? mode,
        turn_intent: opts.turnIntent,
        notes_slug: opts.notesSlug ?? null,
        topic: opts.topic ?? null,
        subtopic: opts.subtopic ?? null,
        active_problem: activeProblem,
        active_notes: activeNotes,
        active_question: activeQuestion,
        revealed_step_index: revealedStepIndex,
      });

      setConversation((c) => [...c, { role: "tutor", text: response.speech }]);
      setWhiteboard((w) => [...w, ...response.whiteboard]);
      setRevealedStepIndex(response.revealed_step_index);
      setMode(response.mode);
      setQuickReplies(response.quick_replies);
      setLastSpeech(response.speech);
      if (response.active_problem) {
        setActiveProblem(response.active_problem);
        setActiveNotes(null);
      }
      if (response.active_notes) {
        setActiveNotes(response.active_notes);
        setActiveProblem(null);
      }
      if (opts.turnIntent === "start_revision") {
        setActiveProblem(null);
        setActiveNotes(null);
      }
      // Always the backend's current value (unchanged, freshly started, or
      // just advanced to the next bank question) — see
      // TutorMessageResponse's docstring in schemas/tutor.py.
      setActiveQuestion(response.active_question);
      setComposer(null);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  function handleSendContinue(text: string) {
    postTurn({ studentMessage: text, turnIntent: "continue" });
  }

  function handleStartNewProblem(text: string, image: ImageInput | null) {
    setWhiteboard([]);
    setRevealedStepIndex(0);
    postTurn({
      studentMessage: text || "(see attached image)",
      turnIntent: "new_problem",
      image,
    });
  }

  function handleStartTeachTopic(topic: AvailableTopicSummary) {
    setWhiteboard([]);
    setRevealedStepIndex(0);
    postTurn({
      studentMessage: `Teach me ${topic.topic_title}.`,
      turnIntent: "teach_topic",
      notesSlug: topic.slug,
      topic: topic.topic,
      subtopic: topic.topic_title,
    });
  }

  function handleStartRevision(topic: string, subtopic: string | null) {
    setWhiteboard([]);
    setRevealedStepIndex(0);
    setMode("revision");
    postTurn({
      studentMessage: `Quiz me on ${topic}${subtopic ? " – " + subtopic : ""}.`,
      turnIntent: "start_revision",
      topic,
      subtopic,
      modeOverride: "revision",
    });
  }

  return (
    <main className="mx-auto flex max-w-5xl flex-col gap-6 px-4 py-8">
      <header>
        <p className="text-xs font-bold uppercase tracking-widest text-tutor-violet">Meet Ada</p>
        <h1 className="text-2xl font-bold text-tutor-ink">EcoMaths by Miss Darine</h1>
        <p className="mt-1 text-sm text-slate-600">
          A private, conversational lesson — Ada teaches using Logic&apos;s verified solutions and
          Newton&apos;s verified notes, one step at a time.
        </p>
      </header>

      {error && (
        <div className="rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>
      )}

      {meta && (
        <section className="flex flex-col gap-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm sm:flex-row sm:items-end sm:justify-between">
          <div className="flex-1">
            <CurriculumSelector
              curricula={meta.curricula}
              curriculum={curriculum}
              level={level}
              onCurriculumChange={setCurriculum}
              onLevelChange={setLevel}
            />
          </div>
          <div className="sm:w-72">
            <ModeSelector
              modes={(meta.tutor_modes as { value: TutorMode; label: string }[]) ?? []}
              mode={mode}
              onChange={setMode}
            />
          </div>
        </section>
      )}

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-[2fr_1fr]">
        <div className="flex flex-col gap-4">
          <Whiteboard blocks={whiteboard} />
          <ChatPanel
            conversation={conversation}
            quickReplies={quickReplies}
            loading={loading}
            error={null}
            composer={composer}
            availableTopics={availableTopics}
            curriculum={curriculum}
            revisionTopics={revisionTopics}
            onOpenComposer={setComposer}
            onSendContinue={handleSendContinue}
            onStartNewProblem={handleStartNewProblem}
            onStartTeachTopic={handleStartTeachTopic}
            onStartRevision={handleStartRevision}
          />
        </div>
        <div>
          <AvatarPanel speech={lastSpeech} loading={loading} />
        </div>
      </div>
    </main>
  );
}
