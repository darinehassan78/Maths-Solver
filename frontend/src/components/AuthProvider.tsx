"use client";

import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { clearToken, fetchMe, login as apiLogin, setToken, signup as apiSignup } from "@/lib/authApi";
import type { User } from "@/lib/authTypes";

interface AuthContextValue {
  user: User | null;
  loading: boolean;
  refresh: () => Promise<void>;
  login: (email: string, password: string) => Promise<void>;
  signup: (email: string, password: string) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextValue | null>(null);

// Wraps the whole app (see app/layout.tsx) so any page/component can call
// useAuth() to know who's signed in — every other feature (Logic, Newton,
// Ada, Assessments) works exactly the same with no account at all; this is
// purely additive for the parts that benefit from one (saved API key across
// devices, premium subscription for Ada's talking-video avatar).
export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  const refresh = useCallback(async () => {
    try {
      const me = await fetchMe();
      setUser(me);
    } catch {
      setUser(null);
    }
  }, []);

  useEffect(() => {
    refresh().finally(() => setLoading(false));
  }, [refresh]);

  async function login(email: string, password: string) {
    const token = await apiLogin(email, password);
    setToken(token.access_token);
    await refresh();
  }

  async function signup(email: string, password: string) {
    const token = await apiSignup(email, password);
    setToken(token.access_token);
    await refresh();
  }

  function logout() {
    clearToken();
    setUser(null);
  }

  return (
    <AuthContext.Provider value={{ user, loading, refresh, login, signup, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
