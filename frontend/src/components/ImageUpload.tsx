"use client";

import { useEffect, useRef, useState } from "react";
import { extractImage, fileToImageInput } from "@/lib/api";
import type { ExtractImageResponse, ImageInput } from "@/lib/types";
import MathRenderer from "./MathRenderer";

export default function ImageUpload({
  onImageReady,
  onUseExtractedText,
  initialFile,
}: {
  onImageReady: (image: ImageInput | null) => void;
  onUseExtractedText: (text: string) => void;
  // A screenshot pasted before this box was open (e.g. into Ada's chat):
  // loaded straight away so the student doesn't have to paste twice.
  initialFile?: File | null;
}) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [extracting, setExtracting] = useState(false);
  const [extracted, setExtracted] = useState<ExtractImageResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function handleFile(file: File) {
    setError(null);
    setExtracted(null);
    setPreviewUrl(URL.createObjectURL(file));

    const image = await fileToImageInput(file);
    onImageReady(image);

    setExtracting(true);
    try {
      const result = await extractImage(image);
      setExtracted(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not read the image.");
    } finally {
      setExtracting(false);
    }
  }

  function clear() {
    setPreviewUrl(null);
    setExtracted(null);
    setError(null);
    onImageReady(null);
    if (inputRef.current) inputRef.current.value = "";
  }

  useEffect(() => {
    if (initialFile) handleFile(initialFile);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [initialFile]);

  // Lets a student crop a region of a PDF/website with their OS's own
  // screenshot tool (Win+Shift+S, Cmd+Shift+4, ...) and paste it straight
  // in — no separate "save file then choose file" round trip. Listens on
  // the whole window rather than just this component so it works the
  // moment the page has focus, without the student needing to click into
  // this specific drop zone first.
  useEffect(() => {
    function handlePaste(e: ClipboardEvent) {
      const items = e.clipboardData?.items;
      if (!items) return;
      for (const item of items) {
        if (item.type.startsWith("image/")) {
          const file = item.getAsFile();
          if (file) {
            e.preventDefault();
            handleFile(file);
          }
          break;
        }
      }
    }
    window.addEventListener("paste", handlePaste);
    return () => window.removeEventListener("paste", handlePaste);
  }, []);

  return (
    <div className="flex flex-col gap-2">
      <span className="text-sm font-medium text-slate-700">Upload screenshot / photo</span>
      <div
        className="flex flex-col items-center justify-center gap-2 rounded-lg border-2 border-dashed border-slate-300 bg-white px-4 py-6 text-center hover:border-brand-400"
        onDragOver={(e) => e.preventDefault()}
        onDrop={(e) => {
          e.preventDefault();
          const file = e.dataTransfer.files?.[0];
          if (file) handleFile(file);
        }}
      >
        {previewUrl ? (
          <img src={previewUrl} alt="Uploaded question" className="max-h-48 rounded-md object-contain" />
        ) : (
          <p className="text-sm text-slate-500">
            Drag & drop an image, click to browse, or take a screenshot of a PDF or website and paste it here
            (Ctrl+V / Cmd+V)
          </p>
        )}
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => inputRef.current?.click()}
            className="rounded-md border border-slate-300 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-brand-400"
          >
            Choose file
          </button>
          {previewUrl && (
            <button
              type="button"
              onClick={clear}
              className="rounded-md border border-slate-300 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-red-400"
            >
              Remove
            </button>
          )}
        </div>
        <input
          ref={inputRef}
          type="file"
          accept="image/png,image/jpeg,image/webp,image/gif"
          className="hidden"
          onChange={(e) => {
            const file = e.target.files?.[0];
            if (file) handleFile(file);
          }}
        />
      </div>

      {extracting && <p className="text-xs text-slate-500">Reading the image…</p>}
      {error && <p className="text-xs text-red-600">{error}</p>}

      {extracted && (
        <div
          className="overflow-hidden rounded-2xl border-2 shadow-sm"
          style={{ borderColor: "#8b5cf655", background: "linear-gradient(135deg, #f3efff 0%, #ffffff 70%)" }}
        >
          <div className="flex flex-wrap items-center gap-3 px-4 pt-3">
            <span aria-hidden className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-[#8b5cf6] text-lg shadow-sm">
              📸
            </span>
            <span className="notes-heading flex-1 text-xl text-[#7c3aed]">Question read from your picture</span>
            <ConfidencePill level={extracted.transcription_confidence} />
          </div>
          <div className="px-4 pb-4 pt-3">
            <div className="rounded-xl border border-[#8b5cf6]/25 bg-white px-4 py-3 text-[15px] leading-relaxed text-notes-ink shadow-sm">
              <MathRenderer text={extracted.extracted_question_text} />
            </div>
            {extracted.ambiguities.length > 0 && (
              <div className="mt-3 rounded-xl border-2 border-amber-300 bg-amber-50 px-4 py-2.5 text-sm text-amber-900">
                <p className="font-bold">⚠ Please check these parts against your picture:</p>
                <ul className="mt-1 list-disc pl-5">
                  {extracted.ambiguities.map((a, i) => (
                    <li key={i}>
                      <MathRenderer text={a} />
                    </li>
                  ))}
                </ul>
              </div>
            )}
            <div className="mt-3 flex flex-wrap items-center gap-3">
              <button
                type="button"
                onClick={() => onUseExtractedText(extracted.extracted_question_text)}
                className="rounded-lg bg-[#8b5cf6] px-4 py-2 text-sm font-bold text-white shadow-sm hover:bg-[#7c3aed]"
              >
                ✎ Use this text
              </button>
              <span className="text-xs text-slate-500">Copies it into the question box so you can correct anything first.</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// How sure the picture reader is: green high, amber medium, red low.
function ConfidencePill({ level }: { level: string }) {
  const key = (level || "").toLowerCase();
  const style =
    key === "high"
      ? "bg-emerald-100 text-emerald-800 border-emerald-300"
      : key === "medium"
        ? "bg-amber-100 text-amber-800 border-amber-300"
        : "bg-red-100 text-red-800 border-red-300";
  const icon = key === "high" ? "✓" : key === "medium" ? "~" : "!";
  return (
    <span className={`rounded-full border px-3 py-0.5 text-xs font-bold ${style}`}>
      {icon} {key ? `${key.charAt(0).toUpperCase()}${key.slice(1)} confidence` : "Confidence unknown"}
    </span>
  );
}
