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
// An escaped "\$" is a literal dollar sign (e.g. "Share \$360 in the ratio
// $2:3:4$"), not a maths delimiter — it's swapped for a private-use
// placeholder before splitting, then turned back into "$" in text (and "\$"
// inside maths) so it can never pair up with a real delimiter.
const DOLLAR = "";

function splitMathSegments(raw: string): { type: "text" | "inline" | "block"; content: string }[] {
  const text = raw.replace(/\\\$/g, DOLLAR);
  const segments: { type: "text" | "inline" | "block"; content: string }[] = [];
  const pattern = /\$\$([^$]+?)\$\$|\$([^$]+?)\$/g;
  let lastIndex = 0;
  let match: RegExpExecArray | null;

  const pushText = (content: string) => {
    if (content) {
      segments.push(
        ...autoWrapBareLatex(content).map((s) => ({
          ...s,
          content: s.content.split(DOLLAR).join(s.type === "text" ? "$" : "\\$"),
        }))
      );
    }
  };
  const mathText = (content: string) => content.split(DOLLAR).join("\\$");

  while ((match = pattern.exec(text)) !== null) {
    if (match.index > lastIndex) {
      pushText(text.slice(lastIndex, match.index));
    }
    if (match[1] !== undefined) {
      segments.push({ type: "block", content: mathText(match[1]) });
    } else {
      segments.push({ type: "inline", content: mathText(match[2]) });
    }
    lastIndex = pattern.lastIndex;
  }
  if (lastIndex < text.length) {
    pushText(text.slice(lastIndex));
  }
  return segments;
}

// **bold** in the text parts (Logic bolds key words), also across maths:
// "**Minimum at $(1, 0)$**" bolds the maths too. A "**" squeezed between two
// word characters is a power written the SymPy way ("x**2"), not bold, so it
// is left as it is; an unpaired "**" is shown literally.
type Piece = { type: "text" | "inline" | "block"; content: string; bold: boolean };
const POWER_BEFORE = /[A-Za-z0-9)]/;
const POWER_AFTER = /[A-Za-z0-9(]/;

function applyBold(segments: { type: "text" | "inline" | "block"; content: string }[]): Piece[] {
  const markers: [number, number][] = [];
  segments.forEach((s, si) => {
    if (s.type !== "text") return;
    let p = s.content.indexOf("**");
    while (p !== -1) {
      const prev = s.content[p - 1] ?? "";
      const next = s.content[p + 2] ?? "";
      if (next !== "*" && !(POWER_BEFORE.test(prev) && POWER_AFTER.test(next))) markers.push([si, p]);
      p = s.content.indexOf("**", p + 2);
    }
  });
  if (markers.length % 2) markers.pop();
  if (markers.length === 0) return segments.map((s) => ({ ...s, bold: false }));

  const out: Piece[] = [];
  let bold = false;
  let m = 0;
  segments.forEach((s, si) => {
    if (s.type !== "text") {
      out.push({ ...s, bold });
      return;
    }
    let start = 0;
    while (m < markers.length && markers[m][0] === si) {
      const pos = markers[m][1];
      if (pos > start) out.push({ type: "text", content: s.content.slice(start, pos), bold });
      bold = !bold;
      start = pos + 2;
      m += 1;
    }
    if (start < s.content.length) out.push({ type: "text", content: s.content.slice(start), bold });
  });
  return out;
}

// *word* -> italics, only when the stars sit at word edges (space or bracket
// before, space or punctuation after), so "2*x*3" style products stay as is.
const ITALIC = /(^|[\s(["'“])\*(?![\s*])([^*\n]{0,60}?[^\s*])\*(?=$|[\s)\].,;:!?"'”])/g;

function withItalics(text: string): React.ReactNode {
  if (!text.includes("*")) return text;
  const out: React.ReactNode[] = [];
  let last = 0;
  let match: RegExpExecArray | null;
  ITALIC.lastIndex = 0;
  while ((match = ITALIC.exec(text)) !== null) {
    const start = match.index + match[1].length;
    out.push(text.slice(last, start));
    out.push(<em key={start}>{match[2]}</em>);
    last = ITALIC.lastIndex;
  }
  out.push(text.slice(last));
  return out;
}

export default function MathRenderer({ text, className }: { text: string; className?: string }) {
  const segments = useMemo(() => applyBold(splitMathSegments(text ?? "")), [text]);

  return (
    <span className={className}>
      {segments.map((segment, i) => {
        if (segment.type === "text") {
          return (
            <span key={i} className={segment.bold ? "whitespace-pre-wrap font-bold" : "whitespace-pre-wrap"}>
              {withItalics(segment.content)}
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
            <div key={i} className={segment.bold ? "overflow-x-auto font-bold" : "overflow-x-auto"} dangerouslySetInnerHTML={{ __html: html }} />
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
        return (
          <span key={i} className={segment.bold ? "whitespace-nowrap font-bold" : "whitespace-nowrap"} dangerouslySetInnerHTML={{ __html: html }} />
        );
      })}
    </span>
  );
}
