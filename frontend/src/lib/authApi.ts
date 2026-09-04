import { request } from "./api";
import type { TokenResponse, User } from "./authTypes";

// A plain localStorage token, not cookies — the frontend and backend can run
// on different origins (dev ports, LAN/Tailscale access, the exe build), so
// a simple Bearer header avoids cross-site cookie configuration entirely.
const TOKEN_KEY = "ai_maths_tutor_token";

export function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return window.localStorage.getItem(TOKEN_KEY);
}

export function setToken(token: string): void {
  window.localStorage.setItem(TOKEN_KEY, token);
}

export function clearToken(): void {
  window.localStorage.removeItem(TOKEN_KEY);
}

export function signup(email: string, password: string): Promise<TokenResponse> {
  return request<TokenResponse>("/api/auth/signup", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
}

export function login(email: string, password: string): Promise<TokenResponse> {
  return request<TokenResponse>("/api/auth/login", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
}

export function fetchMe(): Promise<User> {
  return request<User>("/api/auth/me");
}

export function updateMyApiKey(apiKey: string): Promise<User> {
  return request<User>("/api/auth/me/api-key", {
    method: "PUT",
    body: JSON.stringify({ api_key: apiKey }),
  });
}
