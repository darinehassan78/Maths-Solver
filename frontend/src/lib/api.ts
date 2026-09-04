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

export async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: { "Content-Type": "application/json", ...(options?.headers ?? {}) },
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
