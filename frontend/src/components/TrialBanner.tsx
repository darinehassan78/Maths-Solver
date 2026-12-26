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
    text = (
      <>
        <Link href="/signup" className="font-bold underline">Start your free week</Link>: all notes and past-paper model answers,
        plus {access.trial_free_solves} Logic questions. Then $30/month.
      </>
    );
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
