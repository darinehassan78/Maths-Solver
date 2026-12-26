// Section colours for the syllabus-ordered notes (backend names them in
// app/content/syllabus.py). Plain hex values used through inline styles, so
// they print exactly and aren't subject to Tailwind's class purging.
//   solid: number badge and header band   tint: card background
//   ink:   text on the tint (AA contrast)  line: card border
export interface SectionColour {
  solid: string;
  tint: string;
  ink: string;
  line: string;
}

export const SECTION_COLOURS: Record<string, SectionColour> = {
  blue: { solid: "#1e6bff", tint: "#e8f0ff", ink: "#123d91", line: "#b9d0ff" },
  purple: { solid: "#8b5cf6", tint: "#f1ebff", ink: "#4c2a9e", line: "#d6c6fb" },
  green: { solid: "#22a447", tint: "#e6f7e9", ink: "#145c28", line: "#b5e4bf" },
  orange: { solid: "#f26b1d", tint: "#fff0e6", ink: "#8a3606", line: "#ffcfae" },
  pink: { solid: "#ff3d9a", tint: "#ffe9f3", ink: "#99144f", line: "#ffbedb" },
  magenta: { solid: "#c0007a", tint: "#fbe6f3", ink: "#7a004d", line: "#efb3d8" },
  teal: { solid: "#0f9d8f", tint: "#e2f6f3", ink: "#0a5a52", line: "#a8e0d9" },
  yellow: { solid: "#e0a800", tint: "#fff7d9", ink: "#6e5200", line: "#f5dd85" },
  indigo: { solid: "#4f46e5", tint: "#ebeafd", ink: "#2e2894", line: "#c4c1f7" },
  red: { solid: "#e11d48", tint: "#fde8ed", ink: "#8c0f2c", line: "#f7b6c5" },
  cyan: { solid: "#0891b2", tint: "#e1f5fa", ink: "#065a6f", line: "#a5dcea" },
  slate: { solid: "#64748b", tint: "#eef1f5", ink: "#334155", line: "#cbd3dd" },
  amber: { solid: "#d97706", tint: "#fdf1e1", ink: "#7a4304", line: "#f3cf9c" },
};

export function sectionColour(name: string | undefined | null): SectionColour {
  return SECTION_COLOURS[name ?? ""] ?? SECTION_COLOURS.slate;
}
