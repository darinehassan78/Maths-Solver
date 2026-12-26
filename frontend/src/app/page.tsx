"use client";

import { useEffect, useState } from "react";
import { ApiError, checkWork, fetchMetaOptions, similarQuestion, solvePdf, solveQuestionStream, type SolveStage } from "@/lib/api";
import type {
  CheckWorkResponse,
  ImageInput,
  MetaOptions,
  PdfInput,
  SimilarQuestionResponse,
  SolvePdfResponse,
  SolveResponse,
  TeachingMode,
} from "@/lib/types";
import CurriculumSelector from "@/components/CurriculumSelector";
import TopicSelector from "@/components/TopicSelector";
import TeachingModeSelector from "@/components/TeachingModeSelector";
import QuestionInput from "@/components/QuestionInput";
import ImageUpload from "@/components/ImageUpload";
import PdfUpload from "@/components/PdfUpload";
import { PDF_SOLVE_ENABLED } from "@/lib/features";
import SolutionView from "@/components/SolutionView";
import CheckWorkView from "@/components/CheckWorkView";
import SimilarQuestionView from "@/components/SimilarQuestionView";
import PdfBatchResultsView from "@/components/PdfBatchResultsView";

const STAGE_LABELS: Record<SolveStage, string> = {
  reading: "Reading your picture…",
  classifying: "Reading the question…",
  // Before the first part appears Logic is reasoning the problem through
  // (can be 30-40 s on a hard multi-part question); then it writes.
  writing: "Thinking it through, then writing the solution…",
  checking: "Checking the answer…",
  revising: "Fixing a mistake the check found…",
};

type Result =
  | { kind: "solve"; data: SolveResponse }
  | { kind: "check_work"; data: CheckWorkResponse }
  | { kind: "similar_question"; data: SimilarQuestionResponse }
  | { kind: "pdf_batch"; data: SolvePdfResponse };

export default function HomePage() {
  const [meta, setMeta] = useState<MetaOptions | null>(null);
  const [questionText, setQuestionText] = useState("");
  const [studentWorkText, setStudentWorkText] = useState("");
  const [image, setImage] = useState<ImageInput | null>(null);
  const [pdf, setPdf] = useState<PdfInput | null>(null);
  const [pdfQuestionCount, setPdfQuestionCount] = useState<number | null>(null);
  const [curriculum, setCurriculum] = useState("IB Mathematics AA SL");
  const [level, setLevel] = useState("SL");
  const [topic, setTopic] = useState("Other / Auto-detect");
  const [mode, setMode] = useState<TeachingMode>("teach_me");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<Result | null>(null);
  // Live progress of a single-question solve (steps appear as Logic writes them).
  const [live, setLive] = useState<{ stage: SolveStage; partial: SolveResponse | null } | null>(null);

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

    if (!questionText.trim() && !image && !pdf && mode !== "check_my_work") {
      setError("Please type a question, or upload an image or PDF first.");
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
      } else if (pdf) {
        const data = await solvePdf({
          pdf,
          curriculum,
          level,
          topic,
          teaching_mode: mode,
        });
        setResult({ kind: "pdf_batch", data });
      } else {
        const data = await solveQuestionStream(
          {
            question_text: questionText || null,
            image,
            curriculum,
            level,
            topic,
            teaching_mode: mode,
          },
          (stage, partial) => setLive({ stage, partial })
        );
        setResult({ kind: "solve", data });
      }
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
      setLive(null);
    }
  }

  // While a single question is being solved: where it is up to, for the button.
  const liveLabel = live ? STAGE_LABELS[live.stage] : "Working it out…";

  return (
    <main className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8">
      <header>
        <p className="text-xs font-bold uppercase tracking-widest text-brand-600">Meet Logic</p>
        <h1 className="text-2xl font-bold text-slate-900">EcoMaths by Miss Darine</h1>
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

        {PDF_SOLVE_ENABLED && mode !== "check_my_work" && mode !== "similar_question" && (
          <PdfUpload
            onPdfReady={(nextPdf, count) => {
              setPdf(nextPdf);
              setPdfQuestionCount(count);
            }}
          />
        )}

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
          {loading
            ? pdf
              ? `Solving ${pdfQuestionCount ?? "all the"} question${pdfQuestionCount === 1 ? "" : "s"}… this can take a minute`
              : liveLabel
            : "Solve"}
        </button>

        {error && <p className="text-sm text-red-600">{error}</p>}
      </section>

      {!result && live?.partial && (
        <section className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
          <SolutionView solution={live.partial} liveStage={live.stage} />
        </section>
      )}

      {result && (
        <section className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
          {result.kind === "solve" && <SolutionView solution={result.data} />}
          {result.kind === "check_work" && <CheckWorkView result={result.data} />}
          {result.kind === "similar_question" && <SimilarQuestionView result={result.data} />}
          {result.kind === "pdf_batch" && <PdfBatchResultsView result={result.data} />}
        </section>
      )}
    </main>
  );
}
