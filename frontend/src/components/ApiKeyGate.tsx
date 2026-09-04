"use client";

import { useEffect, useState } from "react";
import { fetchSettingsStatus, saveApiKey } from "@/lib/api";

// Blocks the app behind a one-time "enter your API key" screen when no key
// is configured yet. Only matters for the standalone .exe build, where the
// backend ships with no key baked in and each recipient supplies their own
// free Gemini key instead (see backend/app/api/routes/settings.py) — in
// normal local dev, `.env` already has a key, `/api/settings/status` reports
// true immediately, and this renders nothing.
export default function ApiKeyGate({ children }: { children: React.ReactNode }) {
  const [checked, setChecked] = useState(false);
  const [hasKey, setHasKey] = useState(true);
  const [apiKey, setApiKey] = useState("");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchSettingsStatus()
      .then((status) => setHasKey(status.has_api_key))
      .catch(() => setHasKey(true)) // backend unreachable — let the page's own error handling show that, don't block on it
      .finally(() => setChecked(true));
  }, []);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!apiKey.trim()) return;
    setSaving(true);
    setError(null);
    try {
      const status = await saveApiKey(apiKey.trim());
      setHasKey(status.has_api_key);
    } catch {
      setError("Could not save the key — is the app's backend running?");
    } finally {
      setSaving(false);
    }
  }

  if (!checked || hasKey) return <>{children}</>;

  return (
    <div className="mx-auto flex max-w-md flex-col gap-4 px-4 py-16">
      <h1 className="text-xl font-bold text-slate-900">One-time setup</h1>
      <p className="text-sm text-slate-600">
        This app needs a free Google Gemini API key to answer questions and generate notes. Get
        one at{" "}
        <a
          href="https://aistudio.google.com/apikey"
          target="_blank"
          rel="noreferrer"
          className="font-semibold text-brand-600 underline"
        >
          aistudio.google.com/apikey
        </a>{" "}
        (no card required), then paste it below. It's saved on this computer only and never
        leaves it except to call Google's API directly.
      </p>
      <form onSubmit={handleSubmit} className="flex flex-col gap-3">
        <input
          type="password"
          value={apiKey}
          onChange={(e) => setApiKey(e.target.value)}
          placeholder="AIza..."
          className="rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-brand-600 focus:outline-none"
          autoFocus
        />
        {error && <p className="text-sm text-red-600">{error}</p>}
        <button
          type="submit"
          disabled={saving || !apiKey.trim()}
          className="rounded-lg bg-brand-600 px-4 py-2 text-sm font-semibold text-white transition hover:bg-brand-700 disabled:opacity-50"
        >
          {saving ? "Saving..." : "Save and continue"}
        </button>
      </form>
    </div>
  );
}
