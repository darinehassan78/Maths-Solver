"use client";

import { usePathname, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { fetchMetaOptions } from "@/lib/api";
import ApiKeyGate from "./ApiKeyGate";
import { useAuth } from "./AuthProvider";
import GetApiKeyWizard from "./GetApiKeyWizard";

const PUBLIC_PATHS = ["/login", "/signup"];

// The single place that decides who gets into the app. Two modes, driven by
// the backend's REQUIRE_ACCOUNT setting (app/config.py) and exposed via
// /api/meta/options:
//
// - require_account = false (local dev, the standalone .exe download): the
//   existing single-shared-key flow via ApiKeyGate — unchanged.
// - require_account = true (the real hosted deployment students use): every
//   student must be signed in AND have added their own free Gemini key
//   (GetApiKeyWizard) before reaching anything else, so no student's usage
//   can ever draw on the developer's own key/quota (see
//   app/providers/factory.py's matching backend-side guard).
export default function AccessGate({ children }: { children: React.ReactNode }) {
  const [requireAccount, setRequireAccount] = useState<boolean | null>(null);
  // Live site with the paywall on: no forced log-in (logged-out visitors get
  // previews) and no personal Gemini key (the site pays) — the backend's
  // app/billing/access.py decides what each visitor may use.
  const [paywall, setPaywall] = useState(false);
  const { user, loading } = useAuth();
  const router = useRouter();
  const pathname = usePathname();

  useEffect(() => {
    fetchMetaOptions()
      .then((options) => {
        setPaywall(!!options.paywall_enabled);
        setRequireAccount(options.require_account);
      })
      .catch(() => setRequireAccount(false)); // backend unreachable — let the page's own error handling show that
  }, []);

  useEffect(() => {
    if (requireAccount !== true || paywall || loading) return;
    if (!user && !PUBLIC_PATHS.includes(pathname)) {
      router.push("/login");
    }
  }, [requireAccount, loading, user, pathname, router]);

  if (requireAccount === null) return null; // waiting to know which mode we're in
  if (paywall) return <>{children}</>;

  if (!requireAccount) return <ApiKeyGate>{children}</ApiKeyGate>;

  if (loading) return null;
  if (!user) return PUBLIC_PATHS.includes(pathname) ? <>{children}</> : null; // redirect effect above is in flight
  if (!user.has_gemini_api_key) return <GetApiKeyWizard />;
  return <>{children}</>;
}
