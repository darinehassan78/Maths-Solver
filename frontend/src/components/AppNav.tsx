"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

// Shared entry point for switching between the app's features: Logic
// (the Maths Tutor — solves a question), Newton (the Maths Notes
// Creator — study notes), Assessments & Revision (curriculum-aligned
// practice/tests), and Ada (the AI Maths Tutor — a conversational teaching
// layer on top of Logic and Newton). Added to the root layout so it appears
// on every route without touching any of the other features' own pages.
export default function AppNav() {
  const pathname = usePathname();
  const isNotes = pathname?.startsWith("/notes");
  const isAssessments = pathname?.startsWith("/assessments");
  const isTutor = pathname?.startsWith("/tutor");
  const isLogic = !isNotes && !isAssessments && !isTutor;

  return (
    <nav className="mx-auto flex max-w-3xl flex-wrap items-center gap-2 px-4 pt-6 print:hidden">
      <Link
        href="/"
        title="Logic — solve a question"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          isLogic ? "bg-brand-600 text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Logic <span className="font-normal opacity-80">· Solve</span>
      </Link>
      <Link
        href="/notes"
        title="Newton — study notes"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          isNotes ? "bg-notes-pink text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Newton <span className="font-normal opacity-80">· Notes</span>
      </Link>
      <Link
        href="/assessments"
        title="Assessments & Revision — curriculum-aligned practice"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          isAssessments ? "bg-assess-teal text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Assessments <span className="font-normal opacity-80">· Revision</span>
      </Link>
      <Link
        href="/tutor"
        title="Ada — your private AI maths tutor"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          isTutor ? "bg-tutor-violet text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Ada <span className="font-normal opacity-80">· Tutor</span>
      </Link>
    </nav>
  );
}
