"use client";

import ComingSoon from "@/components/ComingSoon";
import { ASSESSMENTS_ENABLED } from "@/lib/features";

import { useEffect, useMemo, useState } from "react";
import QuestionCard from "@/components/assessments/QuestionCard";
import ResultsSummary from "@/components/assessments/ResultsSummary";
import {
  createAssessment,
  fetchCurriculumMap,
  fetchDiagnostic,
  fetchFeedback,
  markAnswer,
  startRevision,
} from "@/lib/assessmentsApi";
import type {
  MarkResult,
  Question,
  StudentFeedback,
  StudentResponse,
  VerifiedCurriculumTree,
} from "@/lib/assessmentsTypes";
import { ApiError } from "@/lib/api";

type View = "select" | "active" | "results";
type SessionType = "revision" | "topic_test" | "mixed_topic_test" | "diagnostic_assessment";

const DIFFICULTY_OPTIONS = [1, 2, 3, 4, 5];
const DIFFICULTY_LABELS: Record<number, string> = { 1: "Foundation", 2: "Standard", 3: "Challenging", 4: "Exam Style", 5: "Mastery" };

export default function Page() {
  return ASSESSMENTS_ENABLED ? <AssessmentsPage /> : <ComingSoon name="Assessments" />;
}

function AssessmentsPage() {
  const [tree, setTree] = useState<VerifiedCurriculumTree | null>(null);
  const [treeError, setTreeError] = useState<string | null>(null);

  const [curriculum, setCurriculum] = useState("");
  const [yearGrade, setYearGrade] = useState("");
  const [course, setCourse] = useState("");
  const [topic, setTopic] = useState("");
  const [subtopic, setSubtopic] = useState("");
  const [difficulties, setDifficulties] = useState<number[]>([]);
  const [calculatorFilter, setCalculatorFilter] = useState<"any" | "true" | "false">("any");
  const [count, setCount] = useState(10);
  const [targetMarks, setTargetMarks] = useState(30);

  const [view, setView] = useState<View>("select");
  const [sessionType, setSessionType] = useState<SessionType>("revision");
  const [sessionTitle, setSessionTitle] = useState("");
  const [questions, setQuestions] = useState<Question[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [responses, setResponses] = useState<Record<string, string>>({});
  const [answeredIds, setAnsweredIds] = useState<Set<string>>(new Set());
  const [liveResults, setLiveResults] = useState<Record<string, MarkResult>>({});
  const [feedback, setFeedback] = useState<StudentFeedback | null>(null);
  const [busy, setBusy] = useState(false);
  const [actionError, setActionError] = useState<string | null>(null);

  useEffect(() => {
    fetchCurriculumMap()
      .then(setTree)
      .catch((err) => setTreeError(err instanceof Error ? err.message : "Could not load the curriculum map."));
  }, []);

  const years = tree && curriculum ? Object.keys(tree[curriculum]?.years ?? {}) : [];
  const courses = tree && curriculum && yearGrade ? Object.keys(tree[curriculum]?.years[yearGrade]?.courses ?? {}) : [];
  const topics = useMemo(
    () => (tree && curriculum && yearGrade && course ? Object.keys(tree[curriculum]?.years[yearGrade]?.courses[course]?.topics ?? {}) : []),
    [tree, curriculum, yearGrade, course]
  );
  const subtopics = useMemo(
    () => (tree && curriculum && yearGrade && course && topic ? tree[curriculum]?.years[yearGrade]?.courses[course]?.topics[topic] ?? [] : []),
    [tree, curriculum, yearGrade, course, topic]
  );

  const revealAfterEach = sessionType === "revision" || sessionType === "diagnostic_assessment";
  const currentQuestion = questions[currentIndex];
  const allAnswered = questions.length > 0 && answeredIds.size === questions.length;

  function toggleDifficulty(d: number) {
    setDifficulties((prev) => (prev.includes(d) ? prev.filter((x) => x !== d) : [...prev, d]));
  }

  function calculatorSpecValue(): boolean | undefined {
    if (calculatorFilter === "any") return undefined;
    return calculatorFilter === "true";
  }

  function resetSessionState() {
    setCurrentIndex(0);
    setResponses({});
    setAnsweredIds(new Set());
    setLiveResults({});
    setFeedback(null);
    setActionError(null);
  }

  async function handleStartRevision() {
    setBusy(true);
    setActionError(null);
    try {
      const result = await startRevision({
        curriculum,
        year_grade: yearGrade,
        course,
        topic: topic || undefined,
        subtopic: subtopic || undefined,
        difficulties: difficulties.length ? difficulties : undefined,
        calculator_allowed: calculatorSpecValue(),
        count,
      });
      resetSessionState();
      setQuestions(result);
      setSessionType("revision");
      setSessionTitle(`Revision · ${topic || "Mixed topics"}${subtopic ? " · " + subtopic : ""}`);
      setView("active");
    } catch (err) {
      setActionError(err instanceof ApiError ? err.message : "Could not start revision.");
    } finally {
      setBusy(false);
    }
  }

  async function handleCreateAssessment(type: "topic_test" | "mixed_topic_test") {
    setBusy(true);
    setActionError(null);
    try {
      const result = await createAssessment({
        assessment_type: type,
        curriculum,
        year_grade: yearGrade,
        course,
        topics: type === "topic_test" && topic ? [topic] : [],
        subtopics: type === "topic_test" && subtopic ? [subtopic] : [],
        target_marks: targetMarks,
        calculator_allowed: calculatorSpecValue(),
      });
      resetSessionState();
      setQuestions(result.questions);
      setSessionType(type);
      setSessionTitle(result.title);
      setView("active");
    } catch (err) {
      setActionError(err instanceof ApiError ? err.message : "Could not generate this assessment.");
    } finally {
      setBusy(false);
    }
  }

  async function handleDiagnostic() {
    setBusy(true);
    setActionError(null);
    try {
      const result = await fetchDiagnostic(curriculum, yearGrade, course, subtopic);
      resetSessionState();
      setQuestions(result);
      setSessionType("diagnostic_assessment");
      setSessionTitle(`Diagnostic · ${subtopic}`);
      setView("active");
    } catch (err) {
      setActionError(err instanceof ApiError ? err.message : "Could not generate a diagnostic for this subtopic.");
    } finally {
      setBusy(false);
    }
  }

  async function handleAnswerSubmit(answer: string) {
    if (!currentQuestion) return;
    setResponses((prev) => ({ ...prev, [currentQuestion.id]: answer }));
    setAnsweredIds((prev) => new Set(prev).add(currentQuestion.id));
    if (revealAfterEach) {
      try {
        const result = await markAnswer({ question_id: currentQuestion.id, student_answer: answer });
        setLiveResults((prev) => ({ ...prev, [currentQuestion.id]: result }));
      } catch {
        // Marking failure shouldn't block navigation — the student can still see the worked solution.
      }
    }
  }

  async function handleFinish() {
    setBusy(true);
    setActionError(null);
    try {
      const responseList: StudentResponse[] = questions.map((q) => ({ question_id: q.id, student_answer: responses[q.id] ?? "" }));
      const [results, fb] = await Promise.all([
        Promise.all(responseList.map((r) => markAnswer(r))),
        fetchFeedback(responseList),
      ]);
      setLiveResults(Object.fromEntries(results.map((r) => [r.question_id, r])));
      setFeedback(fb);
      setView("results");
    } catch (err) {
      setActionError(err instanceof ApiError ? err.message : "Could not mark this session.");
    } finally {
      setBusy(false);
    }
  }

  // curriculum/yearGrade/course stay set (they're never cleared by
  // resetSessionState/handleRestart) whether the student is still
  // choosing them, or a session was already generated from them — so
  // this reads as "what's selected" pre-generation and "what this
  // session actually is" once a session exists.
  const subtitle =
    curriculum && yearGrade && course
      ? `${curriculum} · ${yearGrade} · ${course}`
      : "Pick your Curriculum, Grade and level — SL or HL, Higher or Foundation — then generate practice questions or a full assessment.";

  function handleRestart() {
    setView("select");
    setQuestions([]);
    resetSessionState();
  }

  if (treeError) {
    return (
      <main className="mx-auto max-w-3xl px-4 py-10">
        <div className="rounded-xl border border-red-200 bg-red-50 p-6 text-center text-sm text-red-700">
          <p className="font-semibold">Couldn&apos;t load Assessments & Revision</p>
          <p className="mt-1">{treeError}</p>
        </div>
      </main>
    );
  }

  if (!tree) {
    return <main className="mx-auto max-w-3xl px-4 py-10 text-center text-sm text-slate-500">Loading curriculum map…</main>;
  }

  return (
    <main className="mx-auto max-w-3xl px-4 pb-16">
      <header className="flex items-start justify-between gap-4 pt-4">
        <div>
          <h1 className="text-2xl font-bold text-assess-ink">Assessments & Revision</h1>
          <p className="mt-1 text-sm text-slate-600">{subtitle}</p>
        </div>
        {view !== "select" && (
          <button
            type="button"
            onClick={handleRestart}
            className="shrink-0 rounded-lg border border-slate-300 px-3 py-1.5 text-sm font-semibold text-slate-600 hover:border-assess-teal hover:text-assess-teal"
          >
            ← Assessments Home
          </button>
        )}
      </header>

      {view === "select" && (
        <section className="mt-6 space-y-5 rounded-2xl border border-assess-teal/15 bg-white p-5 shadow-sm">
          <div className="grid gap-4 sm:grid-cols-2">
            <Field label="Curriculum">
              <select
                value={curriculum}
                onChange={(e) => {
                  setCurriculum(e.target.value);
                  setYearGrade("");
                  setCourse("");
                  setTopic("");
                  setSubtopic("");
                }}
                className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none"
              >
                <option value="">Select…</option>
                {Object.keys(tree).map((c) => (
                  <option key={c} value={c}>
                    {c}
                  </option>
                ))}
              </select>
            </Field>

            <Field label="Year / Grade">
              <select
                value={yearGrade}
                disabled={!curriculum}
                onChange={(e) => {
                  setYearGrade(e.target.value);
                  setCourse("");
                  setTopic("");
                  setSubtopic("");
                }}
                className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none"
              >
                <option value="">Select…</option>
                {years.map((y) => (
                  <option key={y} value={y}>
                    {y}
                  </option>
                ))}
              </select>
            </Field>

            <Field label="Course">
              <select
                value={course}
                disabled={!yearGrade}
                onChange={(e) => {
                  setCourse(e.target.value);
                  setTopic("");
                  setSubtopic("");
                }}
                className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none"
              >
                <option value="">Select…</option>
                {courses.map((c) => (
                  <option key={c} value={c}>
                    {c}
                  </option>
                ))}
              </select>
            </Field>

            <Field label="Topic (optional for Mixed)">
              <select
                value={topic}
                disabled={!course}
                onChange={(e) => {
                  setTopic(e.target.value);
                  setSubtopic("");
                }}
                className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none"
              >
                <option value="">All topics</option>
                {topics.map((t) => (
                  <option key={t} value={t}>
                    {t}
                  </option>
                ))}
              </select>
            </Field>

            <Field label="Subtopic (optional)">
              <select value={subtopic} disabled={!topic} onChange={(e) => setSubtopic(e.target.value)} className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none">
                <option value="">All subtopics</option>
                {subtopics.map((s) => (
                  <option key={s} value={s}>
                    {s}
                  </option>
                ))}
              </select>
            </Field>

            <Field label="Calculator">
              <select value={calculatorFilter} onChange={(e) => setCalculatorFilter(e.target.value as "any" | "true" | "false")} className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none">
                <option value="any">Either</option>
                <option value="true">Calculator allowed</option>
                <option value="false">Non-calculator</option>
              </select>
            </Field>
          </div>

          <div>
            <p className="mb-2 text-xs font-semibold uppercase tracking-wide text-slate-500">Difficulty</p>
            <div className="flex flex-wrap gap-2">
              {DIFFICULTY_OPTIONS.map((d) => (
                <button
                  key={d}
                  type="button"
                  onClick={() => toggleDifficulty(d)}
                  className={`rounded-full border px-3 py-1 text-xs font-semibold transition ${
                    difficulties.includes(d)
                      ? "border-assess-teal bg-assess-teal text-white"
                      : "border-slate-300 bg-white text-slate-600 hover:bg-slate-50"
                  }`}
                >
                  {DIFFICULTY_LABELS[d]}
                </button>
              ))}
            </div>
            <p className="mt-1 text-xs text-slate-400">None selected = any difficulty.</p>
          </div>

          <div className="grid gap-4 sm:grid-cols-2">
            <Field label="Revision: number of questions">
              <input
                type="number"
                min={1}
                max={30}
                value={count}
                onChange={(e) => setCount(Math.max(1, Math.min(30, Number(e.target.value) || 1)))}
                className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none"
              />
            </Field>
            <Field label="Assessment: target marks">
              <input
                type="number"
                min={5}
                max={100}
                value={targetMarks}
                onChange={(e) => setTargetMarks(Math.max(5, Math.min(100, Number(e.target.value) || 5)))}
                className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 disabled:bg-slate-50 disabled:text-slate-400 focus:border-assess-teal focus:outline-none"
              />
            </Field>
          </div>

          {actionError && <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700">{actionError}</p>}

          <div className="flex flex-wrap gap-2 border-t border-slate-100 pt-4">
            <ActionButton disabled={!course || busy} onClick={handleStartRevision}>
              Start Revision
            </ActionButton>
            <ActionButton disabled={!topic || busy} onClick={() => handleCreateAssessment("topic_test")}>
              Create Topic Test
            </ActionButton>
            <ActionButton disabled={!course || busy} onClick={() => handleCreateAssessment("mixed_topic_test")}>
              Create Mixed Assessment
            </ActionButton>
            <ActionButton disabled={!subtopic || busy} onClick={handleDiagnostic}>
              Diagnostic Test
            </ActionButton>
          </div>
        </section>
      )}

      {view === "active" && currentQuestion && (
        <section className="mt-6">
          <div className="mb-3 flex items-center justify-between">
            <h2 className="text-sm font-semibold text-assess-ink">{sessionTitle}</h2>
            <div className="h-2 w-32 overflow-hidden rounded-full bg-slate-100">
              <div
                className="h-full bg-assess-teal transition-all"
                style={{ width: `${(answeredIds.size / questions.length) * 100}%` }}
              />
            </div>
          </div>

          <QuestionCard
            key={currentQuestion.id}
            question={currentQuestion}
            index={currentIndex}
            total={questions.length}
            result={liveResults[currentQuestion.id] ?? null}
            revealed={revealAfterEach}
            answered={answeredIds.has(currentQuestion.id)}
            onSubmit={handleAnswerSubmit}
          />

          {actionError && <p className="mt-3 rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700">{actionError}</p>}

          <div className="mt-4 flex items-center justify-between">
            <button
              type="button"
              disabled={currentIndex === 0}
              onClick={() => setCurrentIndex((i) => Math.max(0, i - 1))}
              className="rounded-lg border border-slate-300 px-4 py-2 text-sm font-semibold text-slate-600 disabled:opacity-40"
            >
              ← Previous
            </button>
            {currentIndex < questions.length - 1 ? (
              <button
                type="button"
                disabled={!answeredIds.has(currentQuestion.id)}
                onClick={() => setCurrentIndex((i) => Math.min(questions.length - 1, i + 1))}
                className="rounded-lg bg-assess-teal px-4 py-2 text-sm font-semibold text-white disabled:opacity-40"
              >
                Next →
              </button>
            ) : (
              <button
                type="button"
                disabled={!allAnswered || busy}
                onClick={handleFinish}
                className="rounded-lg bg-assess-amber px-4 py-2 text-sm font-semibold text-white disabled:opacity-40"
              >
                {busy ? "Marking…" : "Finish & see results"}
              </button>
            )}
          </div>
        </section>
      )}

      {view === "results" && feedback && (
        <section className="mt-6 space-y-6">
          <ResultsSummary feedback={feedback} onRestart={handleRestart} />
          <div>
            <h3 className="mb-3 text-sm font-semibold text-assess-ink">Review your answers</h3>
            <div className="space-y-4">
              {questions.map((q, i) => (
                <QuestionCard
                  key={q.id}
                  question={q}
                  index={i}
                  total={questions.length}
                  result={liveResults[q.id] ?? null}
                  revealed
                  answered
                  onSubmit={() => {}}
                />
              ))}
            </div>
          </div>
        </section>
      )}
    </main>
  );
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <label className="block text-sm">
      <span className="mb-1 block text-xs font-semibold uppercase tracking-wide text-slate-500">{label}</span>
      {children}
    </label>
  );
}

function ActionButton({ children, disabled, onClick }: { children: React.ReactNode; disabled: boolean; onClick: () => void }) {
  return (
    <button
      type="button"
      disabled={disabled}
      onClick={onClick}
      className="rounded-lg bg-assess-teal px-4 py-2 text-sm font-semibold text-white transition hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-30"
    >
      {children}
    </button>
  );
}
