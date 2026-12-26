"use client";

import { useState } from "react";
import { ApiError } from "@/lib/api";
import { updateMyApiKey } from "@/lib/authApi";
import { useAuth } from "./AuthProvider";

// Shown instead of the whole app whenever a signed-in student hasn't yet
// added their own free Gemini key (see AccessGate.tsx + app/config.py's
// REQUIRE_ACCOUNT). Written for students who have never heard of an "API
// key" before — every step is spelled out, nothing assumes prior technical
// knowledge.
export default function GetApiKeyWizard() {
  const { user, refresh, logout } = useAuth();
  const [apiKey, setApiKey] = useState("");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!apiKey.trim()) return;
    setSaving(true);
    setError(null);
    try {
      await updateMyApiKey(apiKey.trim());
      await refresh();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Couldn't save the key — is the backend running?");
    } finally {
      setSaving(false);
    }
  }

  return (
    <main className="mx-auto flex max-w-lg flex-col gap-6 px-4 py-16">
      <div>
        <p className="text-xs font-bold uppercase tracking-widest text-brand-600">One more step</p>
        <h1 className="text-2xl font-bold text-slate-900">Get your free AI key</h1>
        <p className="mt-2 text-sm text-slate-600">
          {user ? `Hi ${user.email}! ` : ""}Before you can start solving, you need a free key of your own from
          Google — this keeps your work separate from everyone else in the class, and it doesn&apos;t cost
          anything.
        </p>
      </div>

      <ol className="flex flex-col gap-4">
        <li className="flex gap-3">
          <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-brand-600 text-xs font-bold text-white">
            1
          </span>
          <div>
            <p className="text-sm font-medium text-slate-800">
              Click the button below and sign in with any Google account (a normal Gmail account works fine)
            </p>
            <a
              href="https://aistudio.google.com/apikey"
              target="_blank"
              rel="noreferrer"
              className="mt-2 inline-block rounded-lg bg-brand-600 px-4 py-2 text-sm font-semibold text-white transition hover:bg-brand-700"
            >
              Open Google AI Studio ↗
            </a>
          </div>
        </li>
        <li className="flex gap-3">
          <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-brand-600 text-xs font-bold text-white">
            2
          </span>
          <p className="text-sm text-slate-700">
            Click the blue <strong>&quot;Create API key&quot;</strong> button. No credit card or payment is ever
            needed for this.
          </p>
        </li>
        <li className="flex gap-3">
          <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-brand-600 text-xs font-bold text-white">
            3
          </span>
          <p className="text-sm text-slate-700">
            Copy the long code it gives you (it starts with <code className="rounded bg-slate-100 px-1">AIza</code>)
            and paste it into the box below.
          </p>
        </li>
      </ol>

      <form
        onSubmit={handleSubmit}
        className="flex flex-col gap-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm"
      >
        <label className="flex flex-col gap-1">
          <span className="text-sm font-medium text-slate-700">Paste your key here</span>
          <input
            type="password"
            value={apiKey}
            onChange={(e) => setApiKey(e.target.value)}
            placeholder="AIza..."
            className="rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-brand-600 focus:outline-none"
            autoFocus
          />
        </label>
        {error && <p className="text-sm text-red-600">{error}</p>}
        <button
          type="submit"
          disabled={saving || !apiKey.trim()}
          className="rounded-lg bg-brand-600 px-4 py-2.5 text-sm font-semibold text-white transition hover:bg-brand-700 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {saving ? "Saving..." : "Save and start solving"}
        </button>
      </form>

      <p className="text-xs text-slate-500">
        Stuck? Ask your teacher for help, or{" "}
        <button type="button" onClick={logout} className="underline hover:text-slate-700">
          sign out
        </button>{" "}
        and try again with a different Google account.
      </p>
    </main>
  );
}
