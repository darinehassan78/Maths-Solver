"use client";

import { useEffect, useState } from "react";
import { request } from "@/lib/api";
import { useAuth } from "@/components/AuthProvider";

interface Stats {
  totals: { students: number; free_trial: number; trial_ended: number; subscribed: number };
  last_7_days: Record<string, number>;
  last_30_days: Record<string, number>;
  people: { email: string; joined: string | null; status: string; logic_questions: number }[];
  recent: { when: string; kind: string; email: string | null; detail: string }[];
}

const KIND_LABEL: Record<string, string> = {
  signup: "Signed up",
  solve: "Logic question",
  checkout_started: "Clicked Subscribe",
  subscribed: "Subscribed",
  subscription_ended: "Subscription ended",
};

const STATUS_STYLE: Record<string, string> = {
  subscribed: "bg-emerald-100 text-emerald-800",
  "free trial": "bg-brand-100 text-brand-800",
  "trial ended": "bg-amber-100 text-amber-800",
  premium: "bg-slate-200 text-slate-700",
};

const day = (iso: string | null) => (iso ? new Date(iso + (iso.endsWith("Z") ? "" : "Z")).toLocaleString() : "");

// The owner's private dashboard (ADMIN_EMAILS only — the backend 404s anyone else).
export default function AdminPage() {
  const { user } = useAuth();
  const [stats, setStats] = useState<Stats | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!user?.is_admin) return;
    request<Stats>("/api/admin/stats").then(setStats).catch((e) => setError(String(e?.message ?? e)));
  }, [user]);

  if (!user?.is_admin) {
    return <main className="mx-auto max-w-3xl px-4 py-10 text-slate-600">This page is private.</main>;
  }
  if (error) return <main className="mx-auto max-w-3xl px-4 py-10 text-red-700">{error}</main>;
  if (!stats) return <main className="mx-auto max-w-3xl px-4 py-10 text-slate-500">Loading…</main>;

  const cards = [
    ["Students signed up", stats.totals.students, "text-slate-900"],
    ["On free trial", stats.totals.free_trial, "text-brand-700"],
    ["Trial ended, not paying", stats.totals.trial_ended, "text-amber-700"],
    ["Subscribed", stats.totals.subscribed, "text-emerald-700"],
  ] as const;

  return (
    <main className="mx-auto max-w-3xl px-4 py-6">
      <h1 className="text-2xl font-bold text-slate-900">Your dashboard</h1>
      <p className="mt-1 text-sm text-slate-500">
        Visitor numbers (everyone who opened the site) are in Vercel → maths-solver-frontend → Analytics.
      </p>

      <div className="mt-5 grid grid-cols-2 gap-3 sm:grid-cols-4">
        {cards.map(([label, n, colour]) => (
          <div key={label} className="rounded-2xl bg-white p-4 shadow-sm ring-1 ring-slate-200">
            <p className={`text-3xl font-extrabold ${colour}`}>{n}</p>
            <p className="mt-1 text-xs font-semibold text-slate-500">{label}</p>
          </div>
        ))}
      </div>

      <div className="mt-5 overflow-x-auto rounded-2xl bg-white shadow-sm ring-1 ring-slate-200">
        <table className="w-full text-sm">
          <thead className="bg-slate-50 text-left text-xs uppercase text-slate-500">
            <tr>
              <th className="px-4 py-2">Activity</th>
              <th className="px-4 py-2 text-right">Last 7 days</th>
              <th className="px-4 py-2 text-right">Last 30 days</th>
            </tr>
          </thead>
          <tbody>
            {Object.keys(KIND_LABEL).map((k) => (
              <tr key={k} className="border-t border-slate-100">
                <td className="px-4 py-2">{KIND_LABEL[k]}</td>
                <td className="px-4 py-2 text-right font-semibold">{stats.last_7_days[k] ?? 0}</td>
                <td className="px-4 py-2 text-right font-semibold">{stats.last_30_days[k] ?? 0}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <h2 className="mt-8 text-lg font-bold text-slate-900">Students</h2>
      <div className="mt-2 overflow-x-auto rounded-2xl bg-white shadow-sm ring-1 ring-slate-200">
        <table className="w-full text-sm">
          <thead className="bg-slate-50 text-left text-xs uppercase text-slate-500">
            <tr>
              <th className="px-4 py-2">Email</th>
              <th className="px-4 py-2">Joined</th>
              <th className="px-4 py-2">Status</th>
              <th className="px-4 py-2 text-right">Logic Qs</th>
            </tr>
          </thead>
          <tbody>
            {stats.people.map((p) => (
              <tr key={p.email} className="border-t border-slate-100">
                <td className="px-4 py-2 font-medium">{p.email}</td>
                <td className="whitespace-nowrap px-4 py-2 text-slate-500">{day(p.joined)}</td>
                <td className="px-4 py-2">
                  <span className={`rounded-full px-2 py-0.5 text-xs font-bold ${STATUS_STYLE[p.status] ?? ""}`}>{p.status}</span>
                </td>
                <td className="px-4 py-2 text-right">{p.logic_questions}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <h2 className="mt-8 text-lg font-bold text-slate-900">Recent activity</h2>
      <ul className="mt-2 divide-y divide-slate-100 rounded-2xl bg-white shadow-sm ring-1 ring-slate-200">
        {stats.recent.length === 0 && <li className="px-4 py-3 text-sm text-slate-500">Nothing yet.</li>}
        {stats.recent.map((e, i) => (
          <li key={i} className="flex flex-wrap justify-between gap-2 px-4 py-2 text-sm">
            <span>
              <b>{KIND_LABEL[e.kind] ?? e.kind}</b> · {e.email ?? "unknown"}
            </span>
            <span className="text-slate-500">{day(e.when)}</span>
          </li>
        ))}
      </ul>
    </main>
  );
}
