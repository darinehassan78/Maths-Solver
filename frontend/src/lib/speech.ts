// Voice for Ada, the AI Maths Tutor — built entirely on the browser's native
// Web Speech API (SpeechSynthesis for her voice, SpeechRecognition for the
// student's 🎤 mic input). Deliberately NOT a paid TTS/STT service: this
// keeps voice zero-cost and dependency-free, and — per the implementation
// plan's modularity requirement — the tutor must keep working even where
// voice is unsupported, which a browser-native API makes trivial: every
// export here just no-ops/returns false when the API isn't present (e.g.
// non-Chromium browsers for recognition) instead of throwing.

// SpeechRecognition isn't in TypeScript's standard DOM lib (unlike
// SpeechSynthesis, which is) — minimal ambient types for just what we use.
interface SpeechRecognitionResultLike {
  0: { transcript: string };
  isFinal: boolean;
}
interface SpeechRecognitionEventLike extends Event {
  results: ArrayLike<SpeechRecognitionResultLike>;
}
interface SpeechRecognitionLike extends EventTarget {
  lang: string;
  interimResults: boolean;
  continuous: boolean;
  start: () => void;
  stop: () => void;
  onresult: ((event: SpeechRecognitionEventLike) => void) | null;
  onerror: ((event: Event) => void) | null;
  onend: (() => void) | null;
}

function getRecognitionCtor(): (new () => SpeechRecognitionLike) | null {
  if (typeof window === "undefined") return null;
  const w = window as unknown as {
    SpeechRecognition?: new () => SpeechRecognitionLike;
    webkitSpeechRecognition?: new () => SpeechRecognitionLike;
  };
  return w.SpeechRecognition ?? w.webkitSpeechRecognition ?? null;
}

export function isSpeechRecognitionSupported(): boolean {
  return getRecognitionCtor() !== null;
}

export function isSpeechSynthesisSupported(): boolean {
  return typeof window !== "undefined" && "speechSynthesis" in window;
}

// Strips the $...$/$$...$$ LaTeX delimiters (and a handful of the most
// common commands) before speaking — MathRenderer needs them for KaTeX, but
// spoken aloud verbatim they read as garbled symbol-soup ("dollar x dollar").
// This is a readability pass, not a full maths-to-speech engine.
export function toSpeakableText(text: string): string {
  return text
    .replace(/\$\$([^$]+)\$\$/g, " $1 ")
    .replace(/\$([^$]+)\$/g, " $1 ")
    .replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g, "$1 over $2")
    .replace(/\\sqrt\{([^{}]*)\}/g, "square root of $1")
    .replace(/\\times/g, "times")
    .replace(/\\div/g, "divided by")
    .replace(/\\cdot/g, "times")
    .replace(/\\pi/g, "pi")
    .replace(/\\theta/g, "theta")
    .replace(/[\\{}]/g, " ")
    .replace(/\^2\b/g, " squared")
    .replace(/\^3\b/g, " cubed")
    .replace(/\^/g, " to the power of ")
    .replace(/_/g, " sub ")
    .replace(/\s+/g, " ")
    .trim();
}

let cachedVoice: SpeechSynthesisVoice | null | undefined;

// Heuristic pick of the warmest available female-sounding voice — browser
// voice lists vary by OS with no reliable "gender" field, so this is a
// best-effort name match, not a guarantee. Falls back to whatever the
// browser considers its default voice.
function pickVoice(): SpeechSynthesisVoice | null {
  if (cachedVoice !== undefined) return cachedVoice;
  const voices = window.speechSynthesis.getVoices();
  if (voices.length === 0) return null;
  const preferredNames = ["Zira", "Aria", "Jenny", "Samantha", "Female", "Google UK English Female"];
  const match =
    voices.find((v) => preferredNames.some((n) => v.name.includes(n))) ??
    voices.find((v) => v.lang.startsWith("en") && /female/i.test(v.name)) ??
    voices.find((v) => v.lang.startsWith("en")) ??
    voices[0];
  cachedVoice = match ?? null;
  return cachedVoice;
}

function speakBrowser(text: string, { onStart, onEnd }: SpeakOptions = {}): void {
  if (!isSpeechSynthesisSupported() || !text.trim()) return;
  window.speechSynthesis.cancel(); // don't let turns overlap/queue up

  const utterance = new SpeechSynthesisUtterance(toSpeakableText(text));
  const voice = pickVoice();
  if (voice) utterance.voice = voice;
  utterance.rate = 0.98; // very slightly slower than default — reads as calmer, less rushed
  utterance.pitch = 1.05;
  utterance.onstart = () => onStart?.();
  utterance.onend = () => onEnd?.();
  utterance.onerror = () => onEnd?.();
  window.speechSynthesis.speak(utterance);
}

let currentAudio: HTMLAudioElement | null = null;

type SpeakOptions = { onStart?: () => void; onEnd?: () => void };

// Ada's real voice: fetches synthesized audio from our own backend (which
// proxies ElevenLabs so the API key never reaches the browser — see
// app/api/routes/tutor.py's /api/tutor/speech). Falls back to the browser's
// built-in voice on ANY failure (no key configured yet, network error,
// ElevenLabs quota) so the tutor never goes silent — see the implementation
// plan's modularity requirement for voice/avatar.
export async function speak(text: string, options: SpeakOptions = {}): Promise<void> {
  if (!text.trim()) return;
  stopSpeaking();

  try {
    const { API_BASE } = await import("./api");
    const res = await fetch(`${API_BASE}/api/tutor/speech`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    if (!res.ok) throw new Error(`Voice synthesis failed (${res.status})`);

    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const audio = new Audio(url);
    currentAudio = audio;
    audio.onplaying = () => options.onStart?.();
    audio.onended = () => {
      URL.revokeObjectURL(url);
      options.onEnd?.();
    };
    audio.onerror = () => {
      URL.revokeObjectURL(url);
      options.onEnd?.();
    };
    await audio.play();
  } catch {
    speakBrowser(text, options); // degrade to the free system voice, never fail silently on top of that
  }
}

// Ada's optional talking-head video (backend/lipsync/service.py, an
// isolated Wav2Lip microservice — see app/api/routes/tutor.py's
// /api/tutor/talking-video). CPU-only inference there is slow (tens of
// seconds per utterance, measured), so AvatarPanel only calls this when the
// student has explicitly turned video mode on, never automatically — and
// must fall back to the existing audio-only speak() above on ANY failure,
// same modularity rule as voice.
export async function fetchTalkingVideo(text: string, signal?: AbortSignal): Promise<Blob> {
  const { API_BASE, authHeader } = await import("./api");
  const res = await fetch(`${API_BASE}/api/tutor/talking-video`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeader() },
    body: JSON.stringify({ text }),
    signal,
  });
  // 401/402 mean "sign in" / "subscribe" — a premium gate (see
  // app/api/routes/tutor.py), not a real outage, but this still throws so
  // the caller's existing any-failure fallback to audio-only kicks in the
  // same way it would for a genuine service outage.
  if (!res.ok) {
    if (res.status === 401) throw new Error("Sign in to use the talking-video avatar");
    if (res.status === 402) throw new Error("Talking-video avatar is a premium feature");
    throw new Error(`Talking video unavailable (${res.status})`);
  }
  return res.blob();
}

export function stopSpeaking(): void {
  if (currentAudio) {
    currentAudio.pause();
    currentAudio = null;
  }
  if (isSpeechSynthesisSupported()) window.speechSynthesis.cancel();
}

// One-shot voice capture for the 🎤 Talk control: starts listening, resolves
// with the transcript on the first final result (or null on error/no speech).
export function listenOnce({
  onListeningChange,
}: {
  onListeningChange?: (listening: boolean) => void;
} = {}): Promise<string | null> {
  const Ctor = getRecognitionCtor();
  if (!Ctor) return Promise.resolve(null);

  return new Promise((resolve) => {
    const recognition = new Ctor();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.continuous = false;

    let settled = false;
    const finish = (value: string | null) => {
      if (settled) return;
      settled = true;
      onListeningChange?.(false);
      resolve(value);
    };

    recognition.onresult = (event) => {
      const transcript = event.results[0]?.[0]?.transcript ?? "";
      finish(transcript || null);
    };
    recognition.onerror = () => finish(null);
    recognition.onend = () => finish(null);

    onListeningChange?.(true);
    recognition.start();
  });
}
