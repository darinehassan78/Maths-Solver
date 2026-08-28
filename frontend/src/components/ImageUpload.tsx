"use client";

import { useRef, useState } from "react";
import { extractImage, fileToImageInput } from "@/lib/api";
import type { ExtractImageResponse, ImageInput } from "@/lib/types";
import MathRenderer from "./MathRenderer";

export default function ImageUpload({
  onImageReady,
  onUseExtractedText,
}: {
  onImageReady: (image: ImageInput | null) => void;
  onUseExtractedText: (text: string) => void;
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
          <p className="text-sm text-slate-500">Drag & drop an image, or click to browse</p>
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
        <div className="rounded-lg border border-slate-200 bg-slate-50 p-3 text-sm">
          <p className="mb-1 text-xs font-medium uppercase tracking-wide text-slate-500">
            Extracted question (confidence: {extracted.transcription_confidence})
          </p>
          <MathRenderer text={extracted.extracted_question_text} />
          {extracted.ambiguities.length > 0 && (
            <ul className="mt-2 list-disc pl-4 text-xs text-amber-700">
              {extracted.ambiguities.map((a, i) => (
                <li key={i}>{a}</li>
              ))}
            </ul>
          )}
          <button
            type="button"
            onClick={() => onUseExtractedText(extracted.extracted_question_text)}
            className="mt-2 rounded-md bg-brand-600 px-3 py-1.5 text-xs font-medium text-white hover:bg-brand-700"
          >
            Use this text
          </button>
        </div>
      )}
    </div>
  );
}
