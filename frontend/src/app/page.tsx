"use client";

import { useEffect, useState } from "react";
import { ApiError, checkWork, fetchMetaOptions, similarQuestion, solveQuestion } from "@/lib/api";
import type {
  CheckWorkResponse,
  ImageInput,
  MetaOptions,
  SimilarQuestionResponse,
  SolveResponse,
  TeachingMode,
} from "@/lib/types";
import CurriculumSelector from "@/components/CurriculumSelector";
import TopicSelector from "@/components/TopicSelector";
import TeachingModeSelector from "@/components/TeachingModeSelector";
import QuestionInput from "@/components/QuestionInput";
import ImageUpload from "@/components/ImageUpload";
import SolutionView from "@/components/SolutionView";
import CheckWorkView from "@/components/CheckWorkView";
import SimilarQuestionView from "@/components/SimilarQuestionView";

type Result =
  | { kind: "solve"; data: SolveResponse }
  | { kind: "check_work"; data: CheckWorkResponse }
  | { kind: "similar_question"; data: SimilarQuestionResponse };

export default function HomePage() {
  const [meta, setMeta] = useState<MetaOptions | null>(null);
  const [questionText, setQuestionText] = useState("");
  const [studentWorkText, setStudentWorkText] = useState("");
  const [image, setImage] = useState<ImageInput | null>(null);
  const [curriculum, setCurriculum] = useState("IB Mathematics AA SL");
  const [level, setLevel] = useState("SL");
  const [topic, setTopic] = useState("Other / Auto-detect");
  const [mode, setMode] = useState<TeachingMode>("teach_me");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<Result | null>(null);

  useEffect(() => {
    fetchMetaOptions()
      .then((options) => {
        setMeta(options);
        setCurriculum((c) => (options.curricula.includes(c) ? c : options.curricula[0]));
        setTopic((t) => (options.topics.includes(t) ? t : options.topics[options.topics.length - 1]));
      })
      .catch(() => setError("Could not reach the tutor backend. Is it running on the configured API URL?"));
  }, []);

  async function handleSubmit() {
    setError(null);
    setResult(null);

    if (!questionText.trim() && !image && mode !== "check_my_work") {
      setError("Please type a question or upload an image first.");
      return;
    }

    setLoading(true);
    try {
      if (mode === "check_my_work") {
        if (!studentWorkText.trim() && !image) {
          setError("Paste or upload your own working to check.");
          setLoading(false);
          return;
        }
        const data = await checkWork({
          question_text: questionText,
          student_work_text: studentWorkText || null,
          student_work_image: image,
          curriculum,
          level,
        });
        setResult({ kind: "check_work", data });
      } else if (mode === "similar_question") {
        const data = await similarQuestion({
          original_question_text: questionText,
          curriculum,
          level,
          topic,
        });
        setResult({ kind: "similar_question", data });
      } else {
        const data = await solveQuestion({
          question_text: questionText || null,
          image,
          curriculum,
          level,
          topic,
          teaching_mode: mode,
        });
        setResult({ kind: "solve", data });
      }
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8">
      <header>
        <p className="text-xs font-bold uppercase tracking-widest text-brand-600">Meet Logic</p>
        <h1 className="text-2xl font-bold text-slate-900">AI Maths Tutor</h1>
        <p className="mt-1 text-sm text-slate-600">
          For IB Maths, GCSE/IGCSE, A-Level, AP Calculus and more — step-by-step, verified solutions.
        </p>
      </header>

      <section className="flex flex-col gap-4 rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
        <QuestionInput
          value={questionText}
          onChange={setQuestionText}
          placeholder={
            mode === "check_my_work"
              ? "Paste the original question here (optional if it's in your uploaded working)."
              : undefined
          }
        />

        {mode === "check_my_work" && (
          <label className="flex flex-col gap-1">
            <span className="text-sm font-medium text-slate-700">Your working</span>
            <textarea
              className="min-h-[100px] rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm focus:border-brand-500 focus:outline-none focus:ring-2 focus:ring-brand-200"
              placeholder="Type your attempted solution here, or upload a photo of it below."
              value={studentWorkText}
              onChange={(e) => setStudentWorkText(e.target.value)}
            />
          </label>
        )}

        <ImageUpload
          onImageReady={setImage}
          onUseExtractedText={(text) =>
            mode === "check_my_work" ? setStudentWorkText(text) : setQuestionText(text)
          }
        />

        {meta && (
          <>
            <CurriculumSelector
              curricula={meta.curricula}
              curriculum={curriculum}
              level={level}
              onCurriculumChange={setCurriculum}
              onLevelChange={setLevel}
            />
            <TopicSelector topics={meta.topics} topic={topic} onChange={setTopic} />
            <TeachingModeSelector modes={meta.teaching_modes} mode={mode} onChange={setMode} />
          </>
        )}

        <button
          type="button"
          disabled={loading}
          onClick={handleSubmit}
          className="rounded-lg bg-brand-600 px-4 py-2.5 text-sm font-semibold text-white transition hover:bg-brand-700 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {loading ? "Working it out…" : "Solve"}
        </button>

        {error && <p className="text-sm text-red-600">{error}</p>}
      </section>

      {result && (
        <section className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
          {result.kind === "solve" && <SolutionView solution={result.data} />}
          {result.kind === "check_work" && <CheckWorkView result={result.data} />}
          {result.kind === "similar_question" && <SimilarQuestionView result={result.data} />}
        </section>
      )}
    </main>
  );
}
