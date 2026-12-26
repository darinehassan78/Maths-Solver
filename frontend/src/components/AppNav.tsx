"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useAuth } from "@/components/AuthProvider";
import { ADA_ENABLED, ASSESSMENTS_ENABLED } from "@/lib/features";

// Shared entry point for switching between the app's features: Logic
// (the Maths Tutor — solves a question), Newton (the Maths Notes
// Creator — study notes), Assessments & Revision (curriculum-aligned
// practice/tests), and Ada (the AI Maths Tutor — a conversational teaching
// layer on top of Logic and Newton). Added to the root layout so it appears
// on every route without touching any of the other features' own pages.
export default function AppNav() {
  const pathname = usePathname();
  const { user } = useAuth();
  const isNotes = pathname?.startsWith("/notes");
  const isAssessments = pathname?.startsWith("/assessments");
  const isTutor = pathname?.startsWith("/tutor");
  const isAccount = pathname?.startsWith("/account") || pathname?.startsWith("/login") || pathname?.startsWith("/signup");
  const isLogic = !isNotes && !isAssessments && !isTutor && !isAccount;

  return (
    <>
    <div className="mx-auto max-w-3xl px-4 pt-5 print:hidden">
      <Link href="/" className="inline-flex items-baseline gap-1.5 text-slate-900 hover:opacity-80">
        <span className="text-xl font-extrabold tracking-tight text-brand-600">EcoMaths</span>
        <span className="text-sm font-semibold text-slate-500">by Miss Darine</span>
      </Link>
    </div>
    <nav className="mx-auto flex max-w-3xl flex-wrap items-center gap-2 px-4 pt-3 print:hidden">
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
      {ASSESSMENTS_ENABLED && (
      <Link
        href="/assessments"
        title="Assessments & Revision — curriculum-aligned practice"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          isAssessments ? "bg-assess-teal text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Assessments <span className="font-normal opacity-80">· Revision</span>
      </Link>
      )}
      {ADA_ENABLED && (
      <Link
        href="/tutor"
        title="Ada — your private AI maths tutor"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          isTutor ? "bg-tutor-violet text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Ada <span className="font-normal opacity-80">· Tutor</span>
      </Link>
      )}
      {user?.is_admin && (
        <Link
          href="/admin"
          title="Your private dashboard"
          className={`ml-auto rounded-full px-4 py-2 text-sm font-semibold transition ${
            pathname?.startsWith("/admin") ? "bg-emerald-600 text-white" : "bg-white text-slate-600 hover:bg-slate-100"
          }`}
        >
          Dashboard
        </Link>
      )}
      <Link
        href={user ? "/account" : "/login"}
        title={user ? "Your account" : "Log in / sign up"}
        className={`${user?.is_admin ? "" : "ml-auto "}rounded-full px-4 py-2 text-sm font-semibold transition ${
          isAccount ? "bg-slate-900 text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        {user ? (
          <>
            Account
            {user.has_active_subscription && <span className="ml-1 opacity-80">· Premium</span>}
          </>
        ) : (
          "Log in"
        )}
      </Link>
    </nav>
    </>
  );
}
