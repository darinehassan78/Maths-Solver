"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { request } from "@/lib/api";
import { useAuth } from "./AuthProvider";

interface Access {
  level: "premium" | "trial" | "locked";
  paywall_enabled: boolean;
  trial_ends_at: string | null;
  solves_left: number | null;
  trial_free_solves: number;
}

// One slim line under the menu on the live site: free-week status, or an
// invitation to start it / subscribe. Hidden when the paywall is off (local).
export default function TrialBanner() {
  const [access, setAccess] = useState<Access | null>(null);
  const { user } = useAuth();
  const pathname = usePathname();

  useEffect(() => {
    const load = () => request<Access>("/api/billing/access").then(setAccess).catch(() => setAccess(null));
    load();
    window.addEventListener("paywall", load);
    window.addEventListener("solve-finished", load);
    return () => {
      window.removeEventListener("paywall", load);
      window.removeEventListener("solve-finished", load);
    };
  }, [user, pathname]);

  if (!access || !access.paywall_enabled || access.level === "premium") return null;
  let text: React.ReactNode;
  if (access.level === "trial") {
    const ms = access.trial_ends_at ? new Date(access.trial_ends_at).getTime() - Date.now() : 0;
    const days = Math.max(1, Math.ceil(ms / 86400000));
    text = (
      <>
        Free week: <b>{days} day{days === 1 ? "" : "s"} left</b> · {access.solves_left} of {access.trial_free_solves} free Logic
        questions left · <Link href="/account" className="font-bold underline">Subscribe $30/month</Link>
      </>
    );
  } else if (!user) {
    const full = pathname === "/" || pathname === "/notes";
    return <FreeTrialPromo solves={access.trial_free_solves} compact={!full} />;
  } else {
    text = (
      <>
        Your free week has ended. <Link href="/account" className="font-bold underline">Subscribe for $30/month</Link> to keep
        using Logic, the notes and the model answers.
      </>
    );
  }
  return (
    <div className="mx-auto mt-3 max-w-3xl px-4 print:hidden">
      <p className="rounded-lg bg-amber-50 px-3 py-2 text-center text-xs text-amber-900">{text}</p>
    </div>
  );
}

const BENEFITS = (solves: number) => [
  "Clear maths revision notes",
  "Step-by-step past paper model answers",
  `${solves} Logic solver questions during your free trial`,
];

function TrialButton() {
  return (
    <div className="flex flex-col items-center gap-1.5 sm:items-start">
      <Link
        href="/signup"
        className="inline-block w-full rounded-full bg-brand-600 px-6 py-3 text-center text-base font-bold text-white shadow-md transition hover:bg-brand-700 sm:w-auto"
      >
        Start my 7-day free trial
      </Link>
      <p className="text-sm text-slate-600">
        <b className="text-slate-900">7 days free</b>, then $30/month
      </p>
    </div>
  );
}

// The invitation shown to visitors who are not logged in: a full section on
// the Logic and Notes home pages, a compact strip everywhere else.
function FreeTrialPromo({ solves, compact }: { solves: number; compact: boolean }) {
  if (compact) {
    return (
      <div className="mx-auto mt-4 max-w-3xl px-4 print:hidden">
        <div className="flex flex-col items-center gap-3 rounded-2xl border border-brand-100 bg-brand-50 p-4 text-center sm:flex-row sm:justify-between sm:text-left">
          <p className="text-sm font-semibold text-brand-900">
            Unlock Miss Darine&apos;s notes and step-by-step model answers, plus {solves} Logic questions.
          </p>
          <TrialButton />
        </div>
      </div>
    );
  }
  return (
    <section className="mx-auto mt-5 max-w-3xl px-4 print:hidden">
      <div className="grid gap-6 overflow-hidden rounded-3xl bg-gradient-to-br from-brand-50 via-white to-pink-50 p-6 shadow-sm ring-1 ring-brand-100 sm:grid-cols-[1.15fr_1fr] sm:p-8">
        <div className="flex flex-col gap-4">
          <span className="w-fit rounded-full bg-brand-600/10 px-3 py-1 text-xs font-bold uppercase tracking-wide text-brand-700">
            Free for 7 days
          </span>
          <h2 className="text-2xl font-extrabold leading-tight text-slate-900 sm:text-3xl">
            Explore Miss Darine&apos;s maths notes and step-by-step past paper solutions
          </h2>
          <p className="text-slate-600">
            Plus try <b>{solves} questions with Logic</b>, the step-by-step maths solver.
          </p>
          <ul className="flex flex-col gap-2">
            {BENEFITS(solves).map((b) => (
              <li key={b} className="flex items-start gap-2 text-sm font-medium text-slate-800">
                <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-emerald-500 text-xs text-white">✓</span>
                {b}
              </li>
            ))}
          </ul>
          <TrialButton />
        </div>
        <SolverPreview />
      </div>
    </section>
  );
}

// A small picture of Logic at work (drawn in code so it stays sharp on every screen).
function SolverPreview() {
  return (
    <div aria-hidden className="self-center rounded-2xl bg-white p-4 shadow-lg ring-1 ring-slate-200 sm:rotate-1">
      <div className="mb-3 flex items-center gap-1.5">
        <span className="h-2.5 w-2.5 rounded-full bg-red-300" />
        <span className="h-2.5 w-2.5 rounded-full bg-amber-300" />
        <span className="h-2.5 w-2.5 rounded-full bg-emerald-300" />
        <span className="ml-2 text-xs font-semibold text-slate-400">Logic · Maths Solver</span>
      </div>
      <p className="rounded-lg bg-slate-50 px-3 py-2 text-sm font-semibold text-slate-800">Solve 2x² − 7x + 3 = 0</p>
      <ol className="mt-3 flex flex-col gap-2 text-sm text-slate-700">
        <li className="flex gap-2">
          <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-brand-600 text-xs font-bold text-white">1</span>
          Factorise: (2x − 1)(x − 3) = 0
        </li>
        <li className="flex gap-2">
          <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-brand-600 text-xs font-bold text-white">2</span>
          Set each bracket to 0: 2x − 1 = 0 or x − 3 = 0
        </li>
      </ol>
      <p className="mt-3 rounded-lg border-2 border-emerald-400 bg-emerald-50 px-3 py-2 text-sm font-bold text-emerald-800">
        Answer: x = ½ or x = 3
      </p>
    </div>
  );
}
