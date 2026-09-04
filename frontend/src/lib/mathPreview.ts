// Converts what a student has typed in an assessments answer box (plain
// text plus the toolbar's Unicode maths symbols) into a LaTeX string for
// a live preview through the shared MathRenderer/KaTeX component. This is
// purely a DISPLAY transform — the raw text the student typed is what
// actually gets submitted and marked (see marking.py's own, independent
// normalisation on the backend); this only has to look right, not match
// exactly the same grammar.
//
// The point of the preview: a bare letter typed in a plain text input
// renders in the browser's normal upright font, but the same letter run
// through KaTeX renders in the slanted serif italic every printed maths
// textbook uses for a variable — that's what makes it look like real
// maths as you type, not just an extra decoration.
export function toLatexPreview(raw: string): string {
  let s = raw;

  // Roots: convert to \sqrt so KaTeX draws the proper radical with the
  // connecting bar, not just the bare unicode glyph on its own.
  s = s.replace(/∛\(([^()]*)\)/g, "\\sqrt[3]{$1}");
  s = s.replace(/∛\s*([0-9A-Za-z.]+)/g, "\\sqrt[3]{$1}");
  s = s.replace(/√\(([^()]*)\)/g, "\\sqrt{$1}");
  s = s.replace(/√\s*([0-9A-Za-z.]+)/g, "\\sqrt{$1}");

  // Fractions: a plain "/" just renders as a slash in KaTeX, not a
  // stacked fraction — turn the toolbar's (num)/(den) template, and any
  // plain digit/digit division, into a proper \frac before anything else
  // touches the string (so a fraction sitting inside an exponent's
  // brackets is already {}-wrapped by the time the exponent rule below
  // looks for a bracket group to promote into the superscript).
  s = s.replace(/\(([^()]*)\)\/\(([^()]*)\)/g, "\\frac{$1}{$2}");
  s = s.replace(/(\d+)\/(\d+)/g, "\\frac{$1}{$2}");

  // Exponents: LaTeX's ^ only groups the next single character unless
  // wrapped in {} — "(...)" from the toolbar's power button needs
  // converting so the whole fraction sits in the superscript, not just
  // the first digit after the opening bracket.
  s = s.replace(/\^\(([^()]*)\)/g, "^{$1}");
  s = s.replace(/\^([0-9A-Za-z])/g, "^{$1}");

  s = s.replace(/π/g, "\\pi ");
  s = s.replace(/θ/g, "\\theta ");
  s = s.replace(/×/g, "\\times ");
  s = s.replace(/÷/g, "\\div ");
  s = s.replace(/∞/g, "\\infty ");
  s = s.replace(/∘/g, "\\circ ");
  s = s.replace(/°/g, "^{\\circ}");
  s = s.replace(/²/g, "^2");
  s = s.replace(/³/g, "^3");

  return s;
}
