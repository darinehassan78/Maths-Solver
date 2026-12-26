"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { request } from "@/lib/api";
import CurriculumSelector from "@/components/CurriculumSelector";
import SyllabusTree from "@/components/notes/SyllabusTree";
import TextbookCourseSection from "@/components/notes/TextbookCourseSection";
import { StarDoodle } from "@/components/notes/Doodle";
import { fetchMetaOptions } from "@/lib/api";
import { fetchSyllabus, fetchTextbookCourses } from "@/lib/notesApi";
import type { SyllabusResponse, TextbookCourse } from "@/lib/notesTypes";
import type { MetaOptions } from "@/lib/types";

// Remembered per browser so coming back to the notes keeps your course.
const CURRICULUM_KEY = "notes.curriculum";

export default function NotesLandingPage() {
  // Private past papers: the card shows only if the backend serves them to
  // this visitor (admin account, or PAST_PAPERS_OPEN on this machine).
  const [pastPapersAvailable, setPastPapersAvailable] = useState(false);
  const [aiPastPapersAvailable, setAiPastPapersAvailable] = useState(false);
  const [aiHlPastPapersAvailable, setAiHlPastPapersAvailable] = useState(false);
  const [chapterReviewsAvailable, setChapterReviewsAvailable] = useState(false);
  useEffect(() => {
    request("/api/past-papers")
      .then(() => setPastPapersAvailable(true))
      .catch(() => setPastPapersAvailable(false));
    request("/api/past-papers?course=ai-sl")
      .then(() => setAiPastPapersAvailable(true))
      .catch(() => setAiPastPapersAvailable(false));
    request("/api/past-papers?course=ai-hl")
      .then(() => setAiHlPastPapersAvailable(true))
      .catch(() => setAiHlPastPapersAvailable(false));
    request("/api/chapter-reviews")
      .then(() => setChapterReviewsAvailable(true))
      .catch(() => setChapterReviewsAvailable(false));
  }, []);
  const [meta, setMeta] = useState<MetaOptions | null>(null);
  const [syllabus, setSyllabus] = useState<SyllabusResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [courses, setCourses] = useState<TextbookCourse[]>([]);

  const [curriculum, setCurriculum] = useState("IB Mathematics AA SL");
  const [level, setLevel] = useState("SL");

  useEffect(() => {
    Promise.all([fetchMetaOptions(), fetchSyllabus()])
      .then(([metaOptions, syllabusData]) => {
        setMeta(metaOptions);
        setSyllabus(syllabusData);
        let saved: string | null = null;
        try {
          saved = window.localStorage.getItem(CURRICULUM_KEY);
        } catch {
          // storage blocked (private window etc.) — just use the default
        }
        setCurriculum((c) => {
          const wanted = saved ?? c;
          return metaOptions.curricula.includes(wanted) ? wanted : metaOptions.curricula[0];
        });
      })
      .catch(() => setError("Could not reach the notes backend. Is it running on the configured API URL?"));
    // Optional extra section — the library still works if this fails.
    fetchTextbookCourses()
      .then((r) => setCourses(r.courses))
      .catch(() => setCourses([]));
  }, []);

  const changeCurriculum = (value: string) => {
    setCurriculum(value);
    try {
      window.localStorage.setItem(CURRICULUM_KEY, value);
    } catch {
      // not remembered — fine
    }
  };

  const sections = useMemo(() => syllabus?.curricula[curriculum] ?? [], [syllabus, curriculum]);
  const coursesForCurriculum = useMemo(
    () => courses.filter((c) => c.applicable_curricula.includes(curriculum)),
    [courses, curriculum]
  );
  const pageCount = useMemo(
    () => sections.reduce((n, s) => n + s.groups.reduce((m, g) => m + g.items.filter((i) => i.available).length, 0), 0),
    [sections]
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
          Colourful, exam-focused revision notes — pick your curriculum and work through it in syllabus
          order, section by section.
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
            onCurriculumChange={changeCurriculum}
            onLevelChange={setLevel}
          />
        </section>
      )}

      {meta && curriculum === "IB Mathematics AA SL" && pastPapersAvailable && (
        <Link
          href="/notes/past-papers"
          className="flex items-center justify-between gap-3 rounded-xl border-2 border-dashed border-notes-magenta/50 bg-white px-4 py-3 shadow-sm hover:bg-pink-50"
        >
          <span>
            <span className="notes-heading block text-lg text-notes-ink">Past Papers · Paper 1 &amp; 2</span>
            <span className="text-xs text-slate-500">Private (admin only) · revision by unit, by topic and by paper, with model answers</span>
          </span>
          <span className="notes-heading text-xl text-notes-magenta">→</span>
        </Link>
      )}

      {meta && curriculum === "IB Mathematics AI SL" && aiPastPapersAvailable && (
        <Link
          href="/notes/past-papers?course=ai-sl&p=1"
          className="flex items-center justify-between gap-3 rounded-xl border-2 border-dashed border-notes-magenta/50 bg-white px-4 py-3 shadow-sm hover:bg-pink-50"
        >
          <span>
            <span className="notes-heading block text-lg text-notes-ink">Past Papers · Paper 1 &amp; Paper 2</span>
            <span className="text-xs text-slate-500">Private (admin only) · by topic and by paper, with model answers</span>
          </span>
          <span className="notes-heading text-xl text-notes-magenta">→</span>
        </Link>
      )}

      {meta && curriculum === "IB Mathematics AI HL" && aiHlPastPapersAvailable && (
        <Link
          href="/notes/past-papers?course=ai-hl&p=1"
          className="flex items-center justify-between gap-3 rounded-xl border-2 border-dashed border-notes-magenta/50 bg-white px-4 py-3 shadow-sm hover:bg-pink-50"
        >
          <span>
            <span className="notes-heading block text-lg text-notes-ink">Past Papers · Paper 1, 2 &amp; 3</span>
            <span className="text-xs text-slate-500">Private (admin only) · by topic and by paper, with model answers</span>
          </span>
          <span className="notes-heading text-xl text-notes-magenta">→</span>
        </Link>
      )}

      {meta && chapterReviewsAvailable && coursesForCurriculum.some((c) => c.id === "edexcel-ial") && (
        <Link
          href="/notes/chapter-reviews"
          className="flex items-center justify-between gap-3 rounded-xl border-2 border-dashed border-notes-magenta/50 bg-white px-4 py-3 shadow-sm hover:bg-pink-50"
        >
          <span>
            <span className="notes-heading block text-lg text-notes-ink">Chapter Reviews</span>
            <span className="text-xs text-slate-500">Private · end-of-chapter reviews from the student books, with model answers</span>
          </span>
          <span className="notes-heading text-xl text-notes-magenta">→</span>
        </Link>
      )}

      {meta && chapterReviewsAvailable && curriculum === "GCSE / IGCSE" && (
        <Link
          href="/notes/chapter-reviews?book=GCSE"
          className="flex items-center justify-between gap-3 rounded-xl border-2 border-dashed border-notes-magenta/50 bg-white px-4 py-3 shadow-sm hover:bg-pink-50"
        >
          <span>
            <span className="notes-heading block text-lg text-notes-ink">Revision Questions</span>
            <span className="text-xs text-slate-500">Private · the end-of-section questions from the GCSE revision guide, with model answers</span>
          </span>
          <span className="notes-heading text-xl text-notes-magenta">→</span>
        </Link>
      )}

      {meta &&
        coursesForCurriculum.map((course) => <TextbookCourseSection key={course.id} course={course} />)}

      {meta && syllabus && (
        <div className="flex flex-col gap-0.5 px-1">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="notes-heading text-sm uppercase tracking-wide text-slate-400">
              {coursesForCurriculum.length > 0 ? "Extras and prior learning" : "Syllabus order"}
            </span>
            <span className="text-xs font-medium text-slate-500">
              {pageCount} {pageCount === 1 ? "page" : "pages"} in {sections.length}{" "}
              {sections.length === 1 ? "section" : "sections"} for {curriculum}
            </span>
          </div>
          {coursesForCurriculum.length > 0 && (
            <p className="text-xs text-slate-500">
              Hand-checked topic pages and a refresher of earlier maths, for extra practice alongside your course.
            </p>
          )}
        </div>
      )}

      {meta && syllabus && <SyllabusTree key={curriculum} sections={sections} curriculum={curriculum} />}
    </main>
  );
}
