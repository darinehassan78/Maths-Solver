import type {
  CheckWorkRequest,
  CheckWorkResponse,
  ExtractImageResponse,
  ImageInput,
  MetaOptions,
  PdfExtractResponse,
  PdfInput,
  SimilarQuestionRequest,
  SimilarQuestionResponse,
  SolvePdfRequest,
  SolvePdfResponse,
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

// FastAPI's HTTPException bodies are `{"detail": "..."}` — surface just the
// message text instead of the raw JSON (which otherwise shows up verbatim
// in error banners across every form in the app). Falls back to the raw
// body for non-JSON or unexpectedly-shaped error responses.
// Live-site paywall (backend app/billing/access.py): a 402 opens the
// "Start your free week / Subscribe" pop-up (components/PaywallModal.tsx),
// whichever page made the request.
function announcePaywall(status: number, body: string) {
  if (status !== 402 || typeof window === "undefined") return;
  let detail: { code?: string; message?: string } = {};
  try {
    const parsed = JSON.parse(body);
    if (parsed && typeof parsed.detail === "object") detail = parsed.detail;
  } catch {
    // ignore
  }
  window.dispatchEvent(new CustomEvent("paywall", { detail }));
}

function extractErrorMessage(body: string): string {
  try {
    const parsed = JSON.parse(body);
    if (parsed && typeof parsed.detail === "string") return parsed.detail;
    // paywall answers (HTTP 402): {"detail": {"code": ..., "message": ...}}
    if (parsed && parsed.detail && typeof parsed.detail.message === "string") return parsed.detail.message;
  } catch {
    // not JSON — fall through to the raw body
  }
  return body;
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
    announcePaywall(res.status, body);
    throw new ApiError(extractErrorMessage(body) || res.statusText, res.status);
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

// Where a live solve is up to (POST /api/solve/stream).
export type SolveStage = "reading" | "classifying" | "writing" | "checking" | "revising";

// The finished part of an answer still being written, filled out with empty
// defaults so SolutionView can show it as it grows.
function partialToSolution(p: Record<string, unknown>, payload: SolveRequest): SolveResponse {
  const str = (k: string) => (typeof p[k] === "string" ? (p[k] as string) : "");
  const steps = Array.isArray(p.steps) ? (p.steps as Record<string, unknown>[]) : [];
  return {
    classification: {
      curriculum: payload.curriculum,
      level: payload.level ?? "",
      topic: str("topic") || "…",
      subtopic: str("subtopic"),
      difficulty: str("difficulty"),
    },
    given: str("given"),
    find: str("find"),
    method_chosen: str("method_chosen"),
    method_rationale: str("method_rationale"),
    command_term: str("command_term") || null,
    steps: steps
      .filter((s) => typeof s.work === "string" && s.work)
      .map((s, i) => ({
        step_number: typeof s.step_number === "number" ? s.step_number : i + 1,
        work: s.work as string,
        explanation: typeof s.explanation === "string" ? s.explanation : "",
      })),
    calculation_check: str("calculation_check"),
    final_answer: str("final_answer"),
    why_method_works: str("why_method_works"),
    alternative_methods: Array.isArray(p.alternative_methods) ? (p.alternative_methods as string[]) : [],
    calculator_notes: str("calculator_notes") || null,
    uncertainty_notes: str("uncertainty_notes") || null,
    verification: { is_correct: true, issues: [], independent_final_answer: null, corrected_final_answer: null, deterministic_checks: [], revised: false },
    knowledge_citations: [],
    teaching_mode: payload.teaching_mode,
    extracted_from_image: null,
    graph: null,
  } as SolveResponse;
}

// Solve with live progress: `onProgress` gets the stage and, once Logic starts
// writing, the answer so far. Resolves with the final checked answer. Falls
// back to the plain /api/solve if the backend has no streaming route.
export async function solveQuestionStream(
  payload: SolveRequest,
  onProgress: (stage: SolveStage, partial: SolveResponse | null) => void
): Promise<SolveResponse> {
  const res = await fetch(`${API_BASE}/api/solve/stream`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeader() },
    body: JSON.stringify(payload),
  });
  if (res.status === 404 || res.status === 405) return solveQuestion(payload);
  if (!res.ok || !res.body) {
    const body = await res.text();
    announcePaywall(res.status, body);
    throw new ApiError(extractErrorMessage(body) || res.statusText, res.status);
  }
  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffered = "";
  let stage: SolveStage = "classifying";
  let partial: SolveResponse | null = null;
  for (;;) {
    const { done, value } = await reader.read();
    buffered += decoder.decode(value, { stream: !done });
    const lines = buffered.split("\n");
    buffered = done ? "" : lines.pop() ?? "";
    for (const line of lines) {
      if (!line.trim()) continue;
      const event = JSON.parse(line);
      if (event.type === "result") {
        if (typeof window !== "undefined") window.dispatchEvent(new Event("solve-finished")); // trial counter
        return event.data as SolveResponse;
      }
      if (event.type === "error") throw new ApiError(event.detail, 500);
      if (event.type === "stage") {
        stage = event.stage;
        if (stage === "revising") partial = null; // the answer is being rewritten
      } else if (event.type === "partial") {
        partial = partialToSolution(event.solution, payload);
      }
      onProgress(stage, partial);
    }
    if (done) break;
  }
  throw new ApiError("The connection closed before the answer finished. Please try again.", 500);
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

export function fileToPdfInput(file: File): Promise<PdfInput> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => {
      const result = reader.result as string;
      const [, base64] = result.split(",");
      resolve({ base64_data: base64 });
    };
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
}

export function extractPdfQuestions(pdf: PdfInput): Promise<PdfExtractResponse> {
  return request<PdfExtractResponse>("/api/extract-pdf", {
    method: "POST",
    body: JSON.stringify({ pdf }),
  });
}

export function solvePdf(payload: SolvePdfRequest): Promise<SolvePdfResponse> {
  return request<SolvePdfResponse>("/api/solve-pdf", { method: "POST", body: JSON.stringify(payload) });
}

export { ApiError };
