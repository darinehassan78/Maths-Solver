"use client";

import katex from "katex";
import { useMemo } from "react";

// Backend agents are instructed to wrap all maths in $...$/$$...$$, but
// that instruction isn't always followed perfectly — a raw, un-delimited
// "\frac{3}{5}" would otherwise render as literal source text instead of
// a fraction. Any leftover plain-text segment that still contains a bare
// LaTeX command gets that specific command (and its {...} groups) promoted
// to math rendering.
//
// IMPORTANT: this must NOT promote the whole surrounding text, only the
// matched command itself. An earlier version promoted the entire segment,
// which meant a single stray "\n" (or similar) anywhere inside a long
// prose paragraph fed the ENTIRE paragraph through KaTeX — and LaTeX math
// mode ignores plain spaces, so real sentences ("Consider the graph")
// rendered with all their spacing stripped ("Considerthegraph"). Matching
// and wrapping only the command itself avoids that: everything else in
// the paragraph stays as ordinary, correctly-spaced text.
//
// A prior version of this used a single regex with a quantified group
// nested inside another quantified group (`(?:\{[^{}]*\})*`) to grab
// trailing brace groups — that shape is a classic catastrophic-
// backtracking risk, and it hung the renderer on real input. This is a
// bounded manual scan instead: every position is visited once, no
// backtracking is possible.
const LETTER = /[a-zA-Z]/;

function autoWrapBareLatex(text: string): { type: "text" | "inline"; content: string }[] {
  if (!text.includes("\\")) {
    return [{ type: "text", content: text }];
  }

  const out: { type: "text" | "inline"; content: string }[] = [];
  const n = text.length;
  let i = 0;
  let textStart = 0;

  while (i < n) {
    if (text[i] === "\\" && i + 1 < n && LETTER.test(text[i + 1])) {
      const commandStart = i;
      i += 1;
      while (i < n && LETTER.test(text[i])) i += 1; // command name

      while (i < n && text[i] === "{") {
        const close = text.indexOf("}", i);
        if (close === -1) break;
        i = close + 1;
      }
      if (i < n && (text[i] === "^" || text[i] === "_")) {
        i += 1;
        while (i < n && !/[\s{}$]/.test(text[i])) i += 1;
      }

      if (commandStart > textStart) {
        out.push({ type: "text", content: text.slice(textStart, commandStart) });
      }
      out.push({ type: "inline", content: text.slice(commandStart, i) });
      textStart = i;
      continue;
    }
    i += 1;
  }
  if (textStart < n) {
    out.push({ type: "text", content: text.slice(textStart) });
  }
  return out;
}

// Splits a string containing plain text mixed with $...$ (inline) and
// $$...$$ (block) LaTeX segments, rendering each math segment with KaTeX.
// Kept deliberately simple (no markdown parser dependency) since solver
// output only ever needs plain text + LaTeX, never rich markdown.
function splitMathSegments(text: string): { type: "text" | "inline" | "block"; content: string }[] {
  const segments: { type: "text" | "inline" | "block"; content: string }[] = [];
  const pattern = /\$\$([^$]+?)\$\$|\$([^$]+?)\$/g;
  let lastIndex = 0;
  let match: RegExpExecArray | null;

  const pushText = (content: string) => {
    if (content) segments.push(...autoWrapBareLatex(content));
  };

  while ((match = pattern.exec(text)) !== null) {
    if (match.index > lastIndex) {
      pushText(text.slice(lastIndex, match.index));
    }
    if (match[1] !== undefined) {
      segments.push({ type: "block", content: match[1] });
    } else {
      segments.push({ type: "inline", content: match[2] });
    }
    lastIndex = pattern.lastIndex;
  }
  if (lastIndex < text.length) {
    pushText(text.slice(lastIndex));
  }
  return segments;
}

export default function MathRenderer({ text, className }: { text: string; className?: string }) {
  const segments = useMemo(() => splitMathSegments(text ?? ""), [text]);

  return (
    <span className={className}>
      {segments.map((segment, i) => {
        if (segment.type === "text") {
          return (
            <span key={i} className="whitespace-pre-wrap">
              {segment.content}
            </span>
          );
        }
        const html = katex.renderToString(segment.content, {
          throwOnError: false,
          displayMode: segment.type === "block",
        });
        // Display-mode KaTeX renders as one un-wrapping line — a long
        // equation (or one authored on a single line rather than split
        // across $$...$$ blocks) can exceed a narrow card/phone width and
        // get silently clipped by the container instead of wrapping.
        // overflow-x-auto turns that into a scrollable line instead of
        // invisible content.
        if (segment.type === "block") {
          return (
            <div key={i} className="overflow-x-auto" dangerouslySetInnerHTML={{ __html: html }} />
          );
        }
        // Inline KaTeX output isn't automatically treated as one unbreakable
        // unit — its internal sub-elements can still get a line break
        // inserted between them, splitting a short equation like
        // "(x-a)^2+(y-b)^2=r^2" mid-formula across two lines when it sits
        // inside wrapping prose. whitespace-nowrap makes the whole equation
        // move to the next line together instead, which is what inline
        // math is for (a short symbol/expression, never a long line — long
        // ones use $$ display blocks, which scroll instead of wrapping).
        return <span key={i} className="whitespace-nowrap" dangerouslySetInnerHTML={{ __html: html }} />;
      })}
    </span>
  );
}
