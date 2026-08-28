"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

// Shared entry point for switching between the two agents: the Maths
// Tutor (solve a question) and the Maths Notes Creator (study notes).
// Added to the root layout so it appears on every route without touching
// either agent's own page.
export default function AppNav() {
  const pathname = usePathname();
  const isNotes = pathname?.startsWith("/notes");

  return (
    <nav className="mx-auto flex max-w-3xl items-center gap-2 px-4 pt-6 print:hidden">
      <Link
        href="/"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          !isNotes ? "bg-brand-600 text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Solve a Question
      </Link>
      <Link
        href="/notes"
        className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
          isNotes ? "bg-notes-pink text-white" : "bg-white text-slate-600 hover:bg-slate-100"
        }`}
      >
        Study Notes
      </Link>
    </nav>
  );
}
