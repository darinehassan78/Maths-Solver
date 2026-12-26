"use client";

import { useEffect } from "react";

// On screen a too-wide display formula scrolls sideways; paper can't scroll,
// so just before printing (or "Save as PDF") each overflowing formula is
// zoomed down to fit the page width, then restored afterwards.
export default function PrintFit() {
  useEffect(() => {
    const shrunk: HTMLElement[] = [];
    // The printed column (A4/Letter minus margins) is about 5% narrower than
    // the on-screen one, so aim a little smaller than the screen width.
    const PRINT_RATIO = 0.94;
    const before = () => {
      document.querySelectorAll<HTMLElement>(".notes-page .overflow-x-auto").forEach((el) => {
        const room = el.clientWidth * PRINT_RATIO;
        if (el.scrollWidth > room + 1) {
          el.style.setProperty("zoom", String(Math.max(0.5, room / el.scrollWidth)));
          shrunk.push(el);
        }
      });
    };
    const after = () => {
      shrunk.splice(0).forEach((el) => el.style.removeProperty("zoom"));
    };
    window.addEventListener("beforeprint", before);
    window.addEventListener("afterprint", after);
    return () => {
      window.removeEventListener("beforeprint", before);
      window.removeEventListener("afterprint", after);
    };
  }, []);
  return null;
}
