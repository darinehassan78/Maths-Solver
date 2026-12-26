"use client";

import Link from "next/link";

// Shown instead of a feature that is switched off (see lib/features.ts), so an
// old bookmark or typed URL lands somewhere friendly rather than a broken page.
export default function ComingSoon({ name }: { name: string }) {
  return (
    <main className="mx-auto max-w-3xl px-4 py-16 text-center">
      <h1 className="text-2xl font-bold text-slate-800">{name} is coming soon</h1>
      <p className="mt-3 text-slate-600">This part of the site isn&apos;t available yet.</p>
      <div className="mt-6 flex justify-center gap-3">
        <Link href="/" className="rounded-full bg-brand-600 px-5 py-2 text-sm font-semibold text-white">
          Logic · Solve
        </Link>
        <Link href="/notes" className="rounded-full bg-notes-pink px-5 py-2 text-sm font-semibold text-white">
          Newton · Notes
        </Link>
      </div>
    </main>
  );
}
