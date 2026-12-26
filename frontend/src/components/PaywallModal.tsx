"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

// Opens when the backend answers 402 (see lib/api.ts announcePaywall).
export default function PaywallModal() {
  const [info, setInfo] = useState<{ code?: string; message?: string } | null>(null);

  useEffect(() => {
    const onPaywall = (e: Event) => setInfo((e as CustomEvent).detail ?? {});
    window.addEventListener("paywall", onPaywall);
    return () => window.removeEventListener("paywall", onPaywall);
  }, []);

  if (!info) return null;
  const signup = info.code === "signup_required";
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/40 px-4 print:hidden" onClick={() => setInfo(null)}>
      <div className="w-full max-w-md rounded-2xl bg-white p-6 text-center shadow-xl" onClick={(e) => e.stopPropagation()}>
        <h2 className="text-xl font-bold text-slate-800">{signup ? "Start your free week" : "Subscribe to keep going"}</h2>
        <p className="mt-2 text-sm text-slate-600">
          {info.message ??
            (signup ? "Create a free account to start your free week." : "Subscribe for $30/month to keep using this.")}
        </p>
        <p className="mt-2 text-xs text-slate-500">
          Free week: all notes and past-paper model answers, plus 5 Logic questions. Then $30/month for everything.
        </p>
        <div className="mt-5 flex justify-center gap-3">
          {signup ? (
            <>
              <Link href="/signup" onClick={() => setInfo(null)} className="rounded-full bg-brand-600 px-5 py-2 text-sm font-semibold text-white">
                Start free week
              </Link>
              <Link href="/login" onClick={() => setInfo(null)} className="rounded-full border border-slate-300 px-5 py-2 text-sm font-semibold text-slate-700">
                Log in
              </Link>
            </>
          ) : (
            <Link href="/account" onClick={() => setInfo(null)} className="rounded-full bg-brand-600 px-5 py-2 text-sm font-semibold text-white">
              Subscribe · $30/month
            </Link>
          )}
          <button type="button" onClick={() => setInfo(null)} className="text-sm text-slate-500 underline">
            Not now
          </button>
        </div>
      </div>
    </div>
  );
}
