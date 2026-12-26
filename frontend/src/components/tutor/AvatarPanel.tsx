"use client";

import { useEffect, useRef, useState } from "react";
import { fetchTalkingVideo, speak, stopSpeaking } from "@/lib/speech";

// Static portrait by default. She "talks" via the browser's/ElevenLabs's
// voice (lib/speech.ts) and gets a subtle breathing/speaking CSS pulse
// instead of true facial animation. Video mode (below) is opt-in: it swaps
// the <img> for a Wav2Lip-generated <video> per turn, but CPU-only
// inference on the isolated lipsync service takes tens of seconds per
// utterance (measured ~50s for a short sentence), so it must never be the
// default path — a student who hasn't asked for video should see exactly
// the same fast audio-only experience as before this existed.
export default function AvatarPanel({
  speech,
  loading,
}: {
  speech: string | null;
  loading: boolean;
}) {
  const [imageFailed, setImageFailed] = useState(false);
  const [speaking, setSpeaking] = useState(false);
  const [muted, setMuted] = useState(false);
  const [videoMode, setVideoMode] = useState(false);
  const [videoUrl, setVideoUrl] = useState<string | null>(null);
  const [videoRendering, setVideoRendering] = useState(false);
  const [videoError, setVideoError] = useState<string | null>(null);
  const lastSpoken = useRef<string | null>(null);
  const videoUrlRef = useRef<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    if (!speech || muted || speech === lastSpoken.current) return;
    lastSpoken.current = speech;

    if (videoMode) {
      abortRef.current?.abort();
      const controller = new AbortController();
      abortRef.current = controller;
      setVideoError(null);
      setVideoRendering(true);
      fetchTalkingVideo(speech, controller.signal)
        .then((blob) => {
          if (controller.signal.aborted) return;
          if (videoUrlRef.current) URL.revokeObjectURL(videoUrlRef.current);
          const url = URL.createObjectURL(blob);
          videoUrlRef.current = url;
          setVideoUrl(url);
          setVideoRendering(false);
        })
        .catch((err) => {
          if (controller.signal.aborted) return;
          setVideoRendering(false);
          setVideoError(err instanceof Error ? err.message : "Video avatar unavailable");
          // Fall back to the always-working audio-only path so a video
          // failure never leaves the student without an answer.
          void speak(speech, { onStart: () => setSpeaking(true), onEnd: () => setSpeaking(false) });
        });
      return;
    }

    void speak(speech, {
      onStart: () => setSpeaking(true),
      onEnd: () => setSpeaking(false),
    });
  }, [speech, muted, videoMode]);

  useEffect(() => {
    return () => {
      abortRef.current?.abort();
      if (videoUrlRef.current) URL.revokeObjectURL(videoUrlRef.current);
    };
  }, []);

  function toggleMuted() {
    setMuted((m) => {
      if (!m) stopSpeaking(); // muting mid-sentence should cut her off immediately
      return !m;
    });
    setSpeaking(false);
  }

  function toggleVideoMode() {
    setVideoMode((v) => {
      if (v) {
        // turning video off: drop any in-flight render and go back to the photo
        abortRef.current?.abort();
        setVideoRendering(false);
        setVideoUrl(null);
      }
      return !v;
    });
  }

  const showVideo = videoMode && videoUrl && !videoRendering;
  // The CSS breathe/speak pulse scales and rotates the whole circle. That
  // suits the still photo, but on a lip-synced video it makes the face
  // wobble, so the video plays perfectly still.
  const motionClass = showVideo ? "" : speaking ? "tutor-avatar-speaking" : "tutor-avatar-idle";

  return (
    <div className="flex flex-col items-center gap-4 rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
      <div
        className={`relative h-40 w-40 overflow-hidden rounded-full ring-4 transition ${
          loading ? "ring-tutor-gold" : "ring-tutor-violet/30"
        } ${motionClass}`}
      >
        {showVideo ? (
          <video
            key={videoUrl}
            src={videoUrl ?? undefined}
            className="h-full w-full object-cover"
            autoPlay
            playsInline
            onPlay={() => setSpeaking(true)}
            onEnded={() => {
              // Back to the (identical-framed) photo instead of freezing on
              // the last frame with her mouth half open.
              setSpeaking(false);
              setVideoUrl(null);
            }}
            onError={() => {
              setSpeaking(false);
              setVideoUrl(null);
            }}
          />
        ) : imageFailed ? (
          <div className="flex h-full w-full items-center justify-center bg-tutor-violet text-3xl font-bold text-white">
            A
          </div>
        ) : (
          <img
            src="/tutor/ada-avatar.png"
            alt="Ada, your AI maths tutor"
            className="h-full w-full object-cover"
            onError={() => setImageFailed(true)}
          />
        )}
        {/* The CSS "blink" bars were removed (2026-12-26): their eye-line was a
            guess that, on this wide portrait, flashed as a dark box in the
            middle of the picture. */}
        {loading && (
          <span className="absolute bottom-1 right-1 h-4 w-4 animate-pulse rounded-full border-2 border-white bg-tutor-gold" />
        )}
        {videoMode && videoRendering && (
          <div className="absolute inset-0 flex items-center justify-center bg-black/40 text-center text-[11px] font-medium text-white">
            Rendering video…
          </div>
        )}
      </div>

      <div className="text-center">
        <p className="text-base font-semibold text-tutor-ink">Ada</p>
        <p className="text-xs text-slate-500">Your private maths tutor</p>
      </div>

      <div className="min-h-[3.5rem] w-full rounded-xl bg-tutor-violet/5 px-3 py-2 text-center text-sm text-tutor-ink">
        {loading ? "…thinking" : speech || "Say hello to get started."}
      </div>

      {videoError && (
        <p className="text-center text-[11px] text-tutor-rose">
          Video avatar unavailable this turn — switched to voice only.
        </p>
      )}

      <div className="flex flex-wrap items-center justify-center gap-2">
        <button
          type="button"
          onClick={toggleMuted}
          className="flex items-center gap-1.5 rounded-full border border-slate-300 px-3 py-1 text-xs font-medium text-slate-600 hover:border-tutor-violet"
          title={muted ? "Turn Ada's voice back on" : "Pause / mute Ada's voice"}
        >
          {muted ? "🔇 Voice off" : speaking ? "⏸ Speaking…" : "🔊 Voice on"}
        </button>
        <button
          type="button"
          onClick={toggleVideoMode}
          title="Talking-head video — generated per reply, takes about a minute (runs on CPU)"
          className={`flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-medium ${
            videoMode
              ? "border-tutor-violet bg-tutor-violet text-white"
              : "border-slate-300 text-slate-600 hover:border-tutor-violet"
          }`}
        >
          🎬 {videoMode ? "Video on (slow)" : "Video off"}
        </button>
      </div>
    </div>
  );
}
