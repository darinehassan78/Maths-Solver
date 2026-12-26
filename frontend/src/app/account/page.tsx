"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { useAuth } from "@/components/AuthProvider";
import { updateMyApiKey } from "@/lib/authApi";
import { fetchPortalUrl, startCheckout } from "@/lib/billingApi";

export default function AccountPage() {
  const { user, loading, logout, refresh } = useAuth();
  const router = useRouter();
  const [apiKey, setApiKey] = useState("");
  const [savingKey, setSavingKey] = useState(false);
  const [keySaved, setKeySaved] = useState(false);
  const [billingBusy, setBillingBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!loading && !user) router.push("/login");
  }, [loading, user, router]);

  async function handleSaveKey(e: React.FormEvent) {
    e.preventDefault();
    if (!apiKey.trim()) return;
    setSavingKey(true);
    setError(null);
    try {
      await updateMyApiKey(apiKey.trim());
      setApiKey("");
      setKeySaved(true);
      await refresh();
    } catch {
      setError("Couldn't save the key — is the backend running?");
    } finally {
      setSavingKey(false);
    }
  }

  async function handleUpgrade() {
    setBillingBusy(true);
    setError(null);
    try {
      const { checkout_url } = await startCheckout();
      window.location.href = checkout_url;
    } catch {
      setError("Couldn't start checkout — is the backend's Stripe configuration set up?");
      setBillingBusy(false);
    }
  }

  async function handleManageSubscription() {
    setBillingBusy(true);
    setError(null);
    try {
      const { portal_url } = await fetchPortalUrl();
      window.location.href = portal_url;
    } catch {
      setError("Couldn't open the billing portal.");
      setBillingBusy(false);
    }
  }

  if (loading || !user) return null;

  return (
    <main className="mx-auto flex max-w-md flex-col gap-6 px-4 py-16">
      <div>
        <h1 className="text-xl font-bold text-slate-900">Your account</h1>
        <p className="text-sm text-slate-600">{user.email}</p>
      </div>

      <section className="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
        <div className="flex items-center justify-between">
          <span className="text-sm font-medium text-slate-700">Subscription</span>
          {user.has_active_subscription ? (
            <span className="rounded-full bg-amber-100 px-2.5 py-0.5 text-xs font-semibold text-amber-700">
              Premium
            </span>
          ) : (
            <span className="rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-semibold text-slate-600">
              Free
            </span>
          )}
        </div>
        {user.has_active_subscription ? (
          <>
            <p className="text-xs text-slate-500">
              Premium is active: unlimited Logic questions, all notes and every past-paper model answer.
            </p>
            <button
              onClick={handleManageSubscription}
              disabled={billingBusy}
              className="mt-1 rounded-lg border border-slate-300 px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-brand-400 disabled:opacity-50"
            >
              Manage subscription
            </button>
          </>
        ) : (
          <>
            <p className="text-xs text-slate-500">
              $30/month: unlimited Logic questions, all notes and every past-paper model answer. New
              accounts get a free week first (5 Logic questions included).
            </p>
            <button
              onClick={handleUpgrade}
              disabled={billingBusy}
              className="mt-1 rounded-lg bg-amber-500 px-3 py-1.5 text-xs font-semibold text-white hover:bg-amber-600 disabled:opacity-50"
            >
              Upgrade to Premium — $30/mo
            </button>
          </>
        )}
      </section>

      <section className="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
        <span className="text-sm font-medium text-slate-700">Your Gemini API key</span>
        <p className="text-xs text-slate-500">
          Saved to your account, so it&apos;s ready on any device you log in on. Get a free key at{" "}
          <a
            href="https://aistudio.google.com/apikey"
            target="_blank"
            rel="noreferrer"
            className="font-semibold text-brand-600 underline"
          >
            aistudio.google.com/apikey
          </a>
          .
        </p>
        <form onSubmit={handleSaveKey} className="flex flex-col gap-2">
          <input
            type="password"
            value={apiKey}
            onChange={(e) => {
              setApiKey(e.target.value);
              setKeySaved(false);
            }}
            placeholder={user.has_gemini_api_key ? "•••••••••••• (saved — enter a new key to replace it)" : "AIza..."}
            className="rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-brand-600 focus:outline-none"
          />
          <button
            type="submit"
            disabled={savingKey || !apiKey.trim()}
            className="self-start rounded-lg border border-slate-300 px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-brand-400 disabled:opacity-50"
          >
            {savingKey ? "Saving..." : "Save key"}
          </button>
          {keySaved && <p className="text-xs text-emerald-600">Saved.</p>}
        </form>
      </section>

      {error && <p className="text-sm text-red-600">{error}</p>}

      <button onClick={logout} className="self-start text-sm text-slate-500 underline hover:text-slate-700">
        Log out
      </button>
    </main>
  );
}
