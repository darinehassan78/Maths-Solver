import type {
  CheckWorkRequest,
  CheckWorkResponse,
  ExtractImageResponse,
  ImageInput,
  MetaOptions,
  SimilarQuestionRequest,
  SimilarQuestionResponse,
  SolveRequest,
  SolveResponse,
} from "./types";

// Shared HTTP client for both agents (Maths Tutor and Maths Notes Creator)
// — same base URL, same error handling, so the notes API client
// (lib/notesApi.ts) reuses `request`/`ApiError` from here rather than
// duplicating fetch/error-parsing logic.
export const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

class ApiError extends Error {
  constructor(message: string, public status: number) {
    super(message);
  }
}

// Attaches a signed-in student's token (see lib/authApi.ts) to every request
// when one's saved, so the backend can prefer their own account's Gemini key
// (app/auth/context.py + app/providers/factory.py) and gate premium features
// — reading localStorage directly here (rather than importing authApi, which
// would create a cycle) keeps this the one place every request flows through.
// Exported because lib/speech.ts's fetchTalkingVideo() calls fetch() directly
// (it needs a Blob response, which the shared `request()` JSON helper below
// doesn't support) and still needs this same header to reach a gated,
// premium-only endpoint.
export function authHeader(): Record<string, string> {
  if (typeof window === "undefined") return {};
  const token = window.localStorage.getItem("ai_maths_tutor_token");
  return token ? { Authorization: `Bearer ${token}` } : {};
}

export async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: { "Content-Type": "application/json", ...authHeader(), ...(options?.headers ?? {}) },
  });
  if (!res.ok) {
    const body = await res.text();
    throw new ApiError(body || res.statusText, res.status);
  }
  return res.json() as Promise<T>;
}

export function fetchMetaOptions(): Promise<MetaOptions> {
  return request<MetaOptions>("/api/meta/options");
}

export interface SettingsStatus {
  has_api_key: boolean;
}

// Used by ApiKeyGate to decide whether to show the "enter your API key"
// setup screen — only relevant for the standalone .exe build, where each
// recipient supplies their own free Gemini key instead of one being shipped
// in the app. Harmless no-op check in normal local dev, where `.env` already
// has a key and this always reports true.
export function fetchSettingsStatus(): Promise<SettingsStatus> {
  return request<SettingsStatus>("/api/settings/status");
}

export function saveApiKey(apiKey: string): Promise<SettingsStatus> {
  return request<SettingsStatus>("/api/settings/api-key", {
    method: "POST",
    body: JSON.stringify({ api_key: apiKey }),
  });
}

export function solveQuestion(payload: SolveRequest): Promise<SolveResponse> {
  return request<SolveResponse>("/api/solve", { method: "POST", body: JSON.stringify(payload) });
}

export function extractImage(image: ImageInput): Promise<ExtractImageResponse> {
  return request<ExtractImageResponse>("/api/extract-image", {
    method: "POST",
    body: JSON.stringify({ image }),
  });
}

export function checkWork(payload: CheckWorkRequest): Promise<CheckWorkResponse> {
  return request<CheckWorkResponse>("/api/check-work", { method: "POST", body: JSON.stringify(payload) });
}

export function similarQuestion(payload: SimilarQuestionRequest): Promise<SimilarQuestionResponse> {
  return request<SimilarQuestionResponse>("/api/similar-question", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function fileToImageInput(file: File): Promise<ImageInput> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => {
      const result = reader.result as string;
      const [, base64] = result.split(",");
      resolve({ base64_data: base64, media_type: file.type });
    };
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
}

export { ApiError };
