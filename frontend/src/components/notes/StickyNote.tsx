const COLORS = {
  yellow: "bg-notes-yellow/90 text-notes-ink",
  pink: "bg-notes-pink text-white",
  blue: "bg-notes-blue text-white",
  lime: "bg-notes-lime text-notes-ink",
  purple: "bg-notes-purple text-white",
  orange: "bg-notes-orange text-white",
  paper: "bg-white text-notes-ink",
} as const;

export type StickyNoteColor = keyof typeof COLORS;

// The base reusable card for every note section — same building block
// reused with different colours/rotation so the visual system stays
// consistent as more topics are added later.
// When printed, a card stays in one piece unless `breakable` is set — long
// cards (formulas, worked example, picture, tips) are breakable so they
// flow onto the next page instead of leaving a half-empty page, while the
// small units inside them use `avoid-break` to stay whole.
export default function StickyNote({
  color = "paper",
  tilt = "none",
  className = "",
  breakable = false,
  children,
}: {
  color?: StickyNoteColor;
  tilt?: "left" | "right" | "none";
  className?: string;
  breakable?: boolean;
  children: React.ReactNode;
}) {
  const tiltClass = tilt === "left" ? "tilt-left" : tilt === "right" ? "tilt-right" : "";
  return (
    <div className={`sticky-note ${breakable ? "" : "avoid-break"} ${tiltClass} ${COLORS[color]} p-5 ${className}`}>{children}</div>
  );
}
