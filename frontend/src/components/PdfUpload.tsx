"use client";

import { useRef, useState } from "react";
import { ApiError, extractPdfQuestions, fileToPdfInput } from "@/lib/api";
import type { PdfInput } from "@/lib/types";

export default function PdfUpload({
  onPdfReady,
}: {
  onPdfReady: (pdf: PdfInput | null, questionCount: number | null) => void;
}) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [fileName, setFileName] = useState<string | null>(null);
  const [extracting, setExtracting] = useState(false);
  const [questionCount, setQuestionCount] = useState<number | null>(null);
  const [totalFound, setTotalFound] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function handleFile(file: File) {
    if (file.type !== "application/pdf" && !file.name.toLowerCase().endsWith(".pdf")) {
      setError("Please upload a PDF file.");
      return;
    }
    setError(null);
    setQuestionCount(null);
    setTotalFound(null);
    setFileName(file.name);
    onPdfReady(null, null);

    const pdf = await fileToPdfInput(file);
    setExtracting(true);
    try {
      const result = await extractPdfQuestions(pdf);
      setQuestionCount(result.questions.length);
      setTotalFound(result.total_questions_found);
      onPdfReady(pdf, result.questions.length);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not read that PDF.");
      onPdfReady(null, null);
    } finally {
      setExtracting(false);
    }
  }

  function clear() {
    setFileName(null);
    setQuestionCount(null);
    setTotalFound(null);
    setError(null);
    onPdfReady(null, null);
    if (inputRef.current) inputRef.current.value = "";
  }

  return (
    <div className="flex flex-col gap-2">
      <span className="text-sm font-medium text-slate-700">Upload a PDF worksheet (solves every question)</span>
      <div
        className="flex flex-col items-center justify-center gap-2 rounded-lg border-2 border-dashed border-slate-300 bg-white px-4 py-6 text-center hover:border-brand-400"
        onDragOver={(e) => e.preventDefault()}
        onDrop={(e) => {
          e.preventDefault();
          const file = e.dataTransfer.files?.[0];
          if (file) handleFile(file);
        }}
      >
        {fileName ? (
          <p className="text-sm font-medium text-slate-700">{fileName}</p>
        ) : (
          <p className="text-sm text-slate-500">Drag & drop a PDF, or click to browse</p>
        )}
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => inputRef.current?.click()}
            className="rounded-md border border-slate-300 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-brand-400"
          >
            Choose file
          </button>
          {fileName && (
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
          accept="application/pdf"
          className="hidden"
          onChange={(e) => {
            const file = e.target.files?.[0];
            if (file) handleFile(file);
          }}
        />
      </div>

      {extracting && <p className="text-xs text-slate-500">Reading the PDF and finding the questions…</p>}
      {error && <p className="text-xs text-red-600">{error}</p>}
      {questionCount !== null && !error && (
        <p className="text-xs text-emerald-700">
          Found {questionCount} question{questionCount === 1 ? "" : "s"}. Hit Solve below to work through all of them.
        </p>
      )}
      {totalFound !== null && questionCount !== null && totalFound > questionCount && (
        <p className="text-xs text-amber-700">
          This PDF has {totalFound} maths questions in total — only the first {questionCount} will be solved in one
          go. Split the PDF or ask again for the rest.
        </p>
      )}
    </div>
  );
}
