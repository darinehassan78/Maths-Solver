"use client";

import type { RefObject } from "react";

// Inserts a maths symbol at the current cursor position in the answer
// input, rather than always appending at the end — "insert" a symbol
// should behave like typing it, wherever the caret happens to be.
// cursorOffset lets a button (like the roots, which insert an empty pair
// of brackets) land the caret INSIDE the brackets instead of after them.
const SYMBOLS: { label: string; insert: string; cursorOffset: number; title: string }[] = [
  { label: "°", insert: "°", cursorOffset: 1, title: "Degree" },
  { label: "π", insert: "π", cursorOffset: 1, title: "Pi" },
  { label: "e", insert: "e", cursorOffset: 1, title: "Euler's number" },
  { label: "√", insert: "√()", cursorOffset: 2, title: "Square root" },
  { label: "∛", insert: "∛()", cursorOffset: 2, title: "Cube root" },
  { label: "^", insert: "^()", cursorOffset: 2, title: "Power / exponent — write a fraction inside for a fractional power, e.g. x^(2/3)" },
  { label: "²", insert: "²", cursorOffset: 1, title: "Squared" },
  { label: "³", insert: "³", cursorOffset: 1, title: "Cubed" },
  { label: "×", insert: "×", cursorOffset: 1, title: "Times" },
  { label: "÷", insert: "÷", cursorOffset: 1, title: "Divide" },
  { label: "⁄", insert: "()/()", cursorOffset: 1, title: "Fraction — write a rational function, e.g. (x+1)/(x-2)" },
  { label: "∘", insert: "∘", cursorOffset: 1, title: "Composite function, e.g. f∘g" },
  { label: "θ", insert: "θ", cursorOffset: 1, title: "Theta" },
  { label: "∞", insert: "∞", cursorOffset: 1, title: "Infinity" },
];

export default function SymbolToolbar({
  inputRef,
  value,
  onChange,
}: {
  inputRef: RefObject<HTMLInputElement | null>;
  value: string;
  onChange: (next: string) => void;
}) {
  function insert(symbol: string, cursorOffset: number) {
    const input = inputRef.current;
    const start = input?.selectionStart ?? value.length;
    const end = input?.selectionEnd ?? value.length;
    const next = value.slice(0, start) + symbol + value.slice(end);
    onChange(next);
    if (input) {
      // Set the native value + cursor synchronously, not just via the
      // React state update — a controlled input only touches the DOM
      // when its value prop actually differs from what's already there,
      // so setting both here first means the cursor lands in the right
      // place immediately instead of racing the next render.
      const pos = start + cursorOffset;
      input.value = next;
      input.focus();
      input.setSelectionRange(pos, pos);
    }
  }

  return (
    <div className="flex flex-wrap gap-1">
      {SYMBOLS.map((s) => (
        <button
          key={s.label}
          type="button"
          title={s.title}
          onClick={() => insert(s.insert, s.cursorOffset)}
          className="flex h-7 w-7 items-center justify-center rounded-md border border-slate-200 bg-white text-sm text-slate-700 hover:border-assess-teal hover:text-assess-teal"
        >
          {s.label}
        </button>
      ))}
    </div>
  );
}
