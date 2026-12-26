// Places diagram labels so they never sit on top of a line, a circle, a dot
// or another label. Each label lists candidate positions in order of
// preference; every candidate is scored (another label overlapped = 100, a
// line/circle/dot crossed = 10 each, distance from the first choice as a
// tie-break) and the cheapest wins — the first clear spot when there is one.

export interface Box {
  left: number;
  right: number;
  top: number;
  bottom: number;
}

export type Obstacle =
  | { kind: "segment"; x1: number; y1: number; x2: number; y2: number }
  | { kind: "circle"; cx: number; cy: number; r: number }
  | { kind: "box"; box: Box };

export interface LabelRequest {
  id: string;
  text: string;
  fontSize: number;
  // Candidate CENTRE positions of the text, best first.
  candidates: { x: number; y: number }[];
}

export interface PlacedText {
  id: string;
  text: string;
  x: number; // centre
  y: number; // baseline
  box: Box;
}

const GLYPH = 0.6; // average glyph width / font size for the app's sans font (generous)

export function textWidth(text: string, fontSize: number): number {
  return Math.max(1, [...text].length) * fontSize * GLYPH;
}

export function boxAt(cx: number, cy: number, text: string, fontSize: number): Box {
  const w = textWidth(text, fontSize);
  const h = fontSize * 1.05;
  return { left: cx - w / 2, right: cx + w / 2, top: cy - h / 2, bottom: cy + h / 2 };
}

export function boxesOverlap(a: Box, b: Box, pad = 2): boolean {
  return !(a.right + pad < b.left || a.left - pad > b.right || a.bottom + pad < b.top || a.top - pad > b.bottom);
}

function segmentHitsBox(o: { x1: number; y1: number; x2: number; y2: number }, b: Box, pad: number): boolean {
  const L = b.left - pad;
  const R = b.right + pad;
  const T = b.top - pad;
  const B = b.bottom + pad;
  // Liang–Barsky clip of the segment against the padded box.
  let t0 = 0;
  let t1 = 1;
  const dx = o.x2 - o.x1;
  const dy = o.y2 - o.y1;
  const checks: [number, number][] = [
    [-dx, o.x1 - L],
    [dx, R - o.x1],
    [-dy, o.y1 - T],
    [dy, B - o.y1],
  ];
  for (const [p, q] of checks) {
    if (p === 0) {
      if (q < 0) return false;
    } else {
      const r = q / p;
      if (p < 0) {
        if (r > t1) return false;
        if (r > t0) t0 = r;
      } else {
        if (r < t0) return false;
        if (r < t1) t1 = r;
      }
    }
  }
  return true;
}

function circleHitsBox(o: { cx: number; cy: number; r: number }, b: Box, pad: number): boolean {
  // The circumference crosses the box if the box is neither wholly inside nor wholly outside.
  const nx = Math.max(b.left - pad, Math.min(o.cx, b.right + pad));
  const ny = Math.max(b.top - pad, Math.min(o.cy, b.bottom + pad));
  const nearest = Math.hypot(nx - o.cx, ny - o.cy);
  const fx = Math.max(Math.abs(b.left - pad - o.cx), Math.abs(b.right + pad - o.cx));
  const fy = Math.max(Math.abs(b.top - pad - o.cy), Math.abs(b.bottom + pad - o.cy));
  const farthest = Math.hypot(fx, fy);
  return nearest <= o.r && farthest >= o.r;
}

export function hits(o: Obstacle, b: Box, pad = 3): boolean {
  if (o.kind === "segment") return segmentHitsBox(o, b, pad);
  if (o.kind === "circle") return circleHitsBox(o, b, pad);
  return boxesOverlap(o.box, b, pad);
}

export function placeLabels(
  requests: LabelRequest[],
  obstacles: Obstacle[],
  bounds: Box,
  fixed: Box[] = []
): PlacedText[] {
  const placed: PlacedText[] = [];
  const taken: Box[] = [...fixed];
  for (const req of requests) {
    if (!req.text) continue;
    let best: PlacedText | null = null;
    let bestScore = Infinity;
    req.candidates.forEach((c, i) => {
      const box = boxAt(c.x, c.y, req.text, req.fontSize);
      const outside =
        Math.max(0, bounds.left - box.left) + Math.max(0, box.right - bounds.right) +
        Math.max(0, bounds.top - box.top) + Math.max(0, box.bottom - bounds.bottom);
      const score =
        taken.filter((t) => boxesOverlap(t, box)).length * 100 +
        obstacles.filter((o) => hits(o, box)).length * 10 +
        outside * 5 +
        i * 0.01;
      if (score < bestScore) {
        bestScore = score;
        best = { id: req.id, text: req.text, x: c.x, y: c.y + req.fontSize * 0.36, box };
      }
    });
    if (best) {
      placed.push(best);
      taken.push((best as PlacedText).box);
    }
  }
  return placed;
}

// Rings of candidate positions around an anchor, starting in direction
// (ux, uy) (unit vector) and sweeping both ways round, at growing distances.
export function ringCandidates(
  ax: number,
  ay: number,
  ux: number,
  uy: number,
  distances: number[],
  halfWidth = 0,
  halfHeight = 7
): { x: number; y: number }[] {
  const base = Math.atan2(uy, ux);
  const sweep = [0, 0.4, -0.4, 0.8, -0.8, 1.2, -1.2, 1.6, -1.6, 2.1, -2.1, 2.6, -2.6, Math.PI];
  const out: { x: number; y: number }[] = [];
  for (const d of distances) {
    for (const s of sweep) {
      const a = base + s;
      // push further out horizontally for wide labels so the text clears the anchor
      out.push({ x: ax + Math.cos(a) * (d + halfWidth * Math.abs(Math.cos(a))), y: ay + Math.sin(a) * (d + halfHeight * Math.abs(Math.sin(a))) });
    }
  }
  return out;
}
