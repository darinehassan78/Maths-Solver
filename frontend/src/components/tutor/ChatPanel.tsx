"use client";

import { useEffect, useRef, useState } from "react";
import MathRenderer from "@/components/MathRenderer";
import ImageUpload from "@/components/ImageUpload";
import type { AvailableTopicSummary } from "@/lib/notesTypes";
import type { ImageInput } from "@/lib/types";
import type { TutorTurn } from "@/lib/tutorTypes";
import { isSpeechRecognitionSupported, listenOnce } from "@/lib/speech";

type ComposerKind = "new_problem" | "teach_topic" | "revision" | null;

export default function ChatPanel({
  conversation,
  quickReplies,
  loading,
  error,
  composer,
  availableTopics,
  curriculum,
  revisionTopics,
  onOpenComposer,
  onSendContinue,
  onStartNewProblem,
  onStartTeachTopic,
  onStartRevision,
}: {
  conversation: TutorTurn[];
  quickReplies: string[];
  loading: boolean;
  error: string | null;
  composer: ComposerKind;
  availableTopics: AvailableTopicSummary[];
  curriculum: string;
  // Topic -> [subtopics], already scoped to a single verified curriculum/
  // year/course combination by the tutor page — see page.tsx's
  // REVISION_YEAR_GRADE/REVISION_COURSE comment. Empty whenever the
  // question bank has nothing verified for the selected curriculum yet.
  revisionTopics: Record<string, string[]>;
  onOpenComposer: (c: ComposerKind) => void;
  onSendContinue: (text: string) => void;
  onStartNewProblem: (text: string, image: ImageInput | null) => void;
  onStartTeachTopic: (topic: AvailableTopicSummary) => void;
  onStartRevision: (topic: string, subtopic: string | null) => void;
}) {
  const [chatText, setChatText] = useState("");
  const [problemText, setProblemText] = useState("");
  const [problemImage, setProblemImage] = useState<ImageInput | null>(null);
  const [selectedSlug, setSelectedSlug] = useState("");
  const [revisionTopic, setRevisionTopic] = useState("");
  const [revisionSubtopic, setRevisionSubtopic] = useState("");
  const [micSupported, setMicSupported] = useState(false);
  const [listening, setListening] = useState(false);
  const listRef = useRef<HTMLDivElement>(null);
  const [pastedFile, setPastedFile] = useState<File | null>(null);

  // Pasting a screenshot (Win+Shift+S then Ctrl+V) anywhere in Ada's chat
  // opens the "New problem" box with the picture already loaded. While that
  // box is open, ImageUpload's own paste listener takes over instead.
  useEffect(() => {
    if (composer === "new_problem") return;
    function handlePaste(e: ClipboardEvent) {
      for (const item of e.clipboardData?.items ?? []) {
        if (item.type.startsWith("image/")) {
          const file = item.getAsFile();
          if (file) {
            e.preventDefault();
            setPastedFile(file);
            onOpenComposer("new_problem");
          }
          break;
        }
      }
    }
    window.addEventListener("paste", handlePaste);
    return () => window.removeEventListener("paste", handlePaste);
  }, [composer, onOpenComposer]);

  useEffect(() => {
    setMicSupported(isSpeechRecognitionSupported());
  }, []);

  async function handleMicClick() {
    const transcript = await listenOnce({ onListeningChange: setListening });
    if (transcript) setChatText((t) => (t ? `${t} ${transcript}` : transcript));
  }

  const topicsForCurriculum = availableTopics.filter((t) => t.applicable_curricula.includes(curriculum));

  function submitChat() {
    if (!chatText.trim() || loading) return;
    onSendContinue(chatText.trim());
    setChatText("");
  }

  function submitNewProblem() {
    if ((!problemText.trim() && !problemImage) || loading) return;
    onStartNewProblem(problemText.trim(), problemImage);
    setProblemText("");
    setProblemImage(null);
    setPastedFile(null);
  }

  function submitTeachTopic() {
    const topic = topicsForCurriculum.find((t) => t.slug === selectedSlug);
    if (!topic || loading) return;
    onStartTeachTopic(topic);
    setSelectedSlug("");
  }

  const revisionTopicNames = Object.keys(revisionTopics);
  const revisionSubtopics = revisionTopic ? revisionTopics[revisionTopic] ?? [] : [];

  function submitRevision() {
    if (!revisionTopic || loading) return;
    onStartRevision(revisionTopic, revisionSubtopic || null);
    setRevisionTopic("");
    setRevisionSubtopic("");
  }

  return (
    <div className="flex flex-col gap-3 rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
      <div ref={listRef} className="flex max-h-72 flex-col gap-2 overflow-y-auto pr-1">
        {conversation.map((turn, i) => (
          <div
            key={i}
            className={`max-w-[85%] rounded-xl px-3 py-2 text-sm ${
              turn.role === "tutor"
                ? "self-start bg-tutor-violet/10 text-tutor-ink"
                : "self-end bg-slate-100 text-slate-800"
            }`}
          >
            <MathRenderer text={turn.text} />
          </div>
        ))}
        {loading && (
          <div className="self-start rounded-xl bg-tutor-violet/10 px-3 py-2 text-sm text-tutor-ink/60">
            Ada is thinking…
          </div>
        )}
      </div>

      {error && <p className="text-sm text-red-600">{error}</p>}

      {quickReplies.length > 0 && !composer && (
        <div className="flex flex-wrap gap-2">
          {quickReplies.map((qr) => (
            <button
              key={qr}
              type="button"
              disabled={loading}
              onClick={() => onSendContinue(qr)}
              className="rounded-full border border-tutor-violet/40 bg-white px-3 py-1 text-xs font-medium text-tutor-violet hover:bg-tutor-violet/10 disabled:opacity-50"
            >
              {qr}
            </button>
          ))}
        </div>
      )}

      <div className="flex flex-wrap gap-2 border-t border-slate-100 pt-2 text-xs">
        <button
          type="button"
          onClick={() => onOpenComposer(composer === "new_problem" ? null : "new_problem")}
          className={`rounded-full border px-3 py-1 font-medium ${
            composer === "new_problem" ? "border-tutor-violet bg-tutor-violet text-white" : "border-slate-300 text-slate-600"
          }`}
        >
          📷 New problem
        </button>
        <button
          type="button"
          onClick={() => onOpenComposer(composer === "teach_topic" ? null : "teach_topic")}
          className={`rounded-full border px-3 py-1 font-medium ${
            composer === "teach_topic" ? "border-tutor-violet bg-tutor-violet text-white" : "border-slate-300 text-slate-600"
          }`}
        >
          📘 Teach me a topic
        </button>
        {revisionTopicNames.length > 0 && (
          <button
            type="button"
            onClick={() => onOpenComposer(composer === "revision" ? null : "revision")}
            className={`rounded-full border px-3 py-1 font-medium ${
              composer === "revision" ? "border-tutor-violet bg-tutor-violet text-white" : "border-slate-300 text-slate-600"
            }`}
          >
            🎯 Revision quiz
          </button>
        )}
        <button
          type="button"
          disabled={loading}
          onClick={() => onSendContinue("Give me a hint.")}
          className="rounded-full border border-slate-300 px-3 py-1 font-medium text-slate-600 hover:border-tutor-gold disabled:opacity-50"
        >
          💡 Hint
        </button>
        <button
          type="button"
          disabled={loading}
          onClick={() => onSendContinue("Can you explain that differently?")}
          className="rounded-full border border-slate-300 px-3 py-1 font-medium text-slate-600 hover:border-tutor-gold disabled:opacity-50"
        >
          🔄 Explain differently
        </button>
        <button
          type="button"
          disabled={loading}
          onClick={() => onSendContinue("Go back to the last step, please.")}
          className="rounded-full border border-slate-300 px-3 py-1 font-medium text-slate-600 hover:border-tutor-gold disabled:opacity-50"
        >
          ↩ Go back
        </button>
      </div>

      {composer === "new_problem" && (
        <div className="flex flex-col gap-2 rounded-xl border border-dashed border-tutor-violet/40 bg-tutor-violet/5 p-3">
          <textarea
            className="min-h-[70px] rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-tutor-violet focus:outline-none focus:ring-2 focus:ring-tutor-violet/20"
            placeholder="Type or paste the question you'd like Ada to walk you through…"
            value={problemText}
            onChange={(e) => setProblemText(e.target.value)}
          />
          <ImageUpload onImageReady={setProblemImage} onUseExtractedText={setProblemText} initialFile={pastedFile} />
          <button
            type="button"
            disabled={loading || (!problemText.trim() && !problemImage)}
            onClick={submitNewProblem}
            className="self-end rounded-lg bg-tutor-violet px-4 py-2 text-sm font-semibold text-white disabled:cursor-not-allowed disabled:opacity-50"
          >
            Ask Ada
          </button>
        </div>
      )}

      {composer === "teach_topic" && (
        <div className="flex flex-col gap-2 rounded-xl border border-dashed border-tutor-violet/40 bg-tutor-violet/5 p-3">
          <select
            className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-tutor-violet focus:outline-none focus:ring-2 focus:ring-tutor-violet/20"
            value={selectedSlug}
            onChange={(e) => setSelectedSlug(e.target.value)}
          >
            <option value="">Pick a topic…</option>
            {topicsForCurriculum.map((t) => (
              <option key={t.slug} value={t.slug}>
                {t.topic_title}
              </option>
            ))}
          </select>
          {topicsForCurriculum.length === 0 && (
            <p className="text-xs text-slate-500">No notes topics published yet for {curriculum}.</p>
          )}
          <button
            type="button"
            disabled={loading || !selectedSlug}
            onClick={submitTeachTopic}
            className="self-end rounded-lg bg-tutor-violet px-4 py-2 text-sm font-semibold text-white disabled:cursor-not-allowed disabled:opacity-50"
          >
            Teach me this
          </button>
        </div>
      )}

      {composer === "revision" && (
        <div className="flex flex-col gap-2 rounded-xl border border-dashed border-tutor-violet/40 bg-tutor-violet/5 p-3">
          <p className="text-xs text-slate-500">
            Real exam-style questions from the verified question bank, marked automatically.
          </p>
          <select
            className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-tutor-violet focus:outline-none focus:ring-2 focus:ring-tutor-violet/20"
            value={revisionTopic}
            onChange={(e) => {
              setRevisionTopic(e.target.value);
              setRevisionSubtopic("");
            }}
          >
            <option value="">Pick a topic…</option>
            {revisionTopicNames.map((t) => (
              <option key={t} value={t}>
                {t}
              </option>
            ))}
          </select>
          {revisionSubtopics.length > 0 && (
            <select
              className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-tutor-violet focus:outline-none focus:ring-2 focus:ring-tutor-violet/20"
              value={revisionSubtopic}
              onChange={(e) => setRevisionSubtopic(e.target.value)}
            >
              <option value="">Any subtopic</option>
              {revisionSubtopics.map((s) => (
                <option key={s} value={s}>
                  {s}
                </option>
              ))}
            </select>
          )}
          <button
            type="button"
            disabled={loading || !revisionTopic}
            onClick={submitRevision}
            className="self-end rounded-lg bg-tutor-violet px-4 py-2 text-sm font-semibold text-white disabled:cursor-not-allowed disabled:opacity-50"
          >
            Quiz me
          </button>
        </div>
      )}

      {!composer && (
        <div className="flex gap-2">
          {micSupported && (
            <button
              type="button"
              disabled={loading}
              onClick={handleMicClick}
              title="Talk to Ada"
              className={`rounded-lg border px-3 py-2 text-sm disabled:cursor-not-allowed disabled:opacity-50 ${
                listening
                  ? "animate-pulse border-tutor-rose bg-tutor-rose/10 text-tutor-rose"
                  : "border-slate-300 text-slate-600 hover:border-tutor-violet"
              }`}
            >
              {listening ? "🎤 Listening…" : "🎤"}
            </button>
          )}
          <input
            className="flex-1 rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-tutor-violet focus:outline-none focus:ring-2 focus:ring-tutor-violet/20"
            placeholder="Reply to Ada… (or paste a screenshot with Ctrl+V)"
            value={chatText}
            onChange={(e) => setChatText(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") submitChat();
            }}
          />
          <button
            type="button"
            disabled={loading || !chatText.trim()}
            onClick={submitChat}
            className="rounded-lg bg-tutor-violet px-4 py-2 text-sm font-semibold text-white disabled:cursor-not-allowed disabled:opacity-50"
          >
            Send
          </button>
        </div>
      )}
    </div>
  );
}
