import { useId } from "react";
import type { NoteDiagram, TreeNode } from "@/lib/notesTypes";
import {
  boxAt,
  boxesOverlap,
  hits,
  placeLabels,
  ringCandidates,
  textWidth,
  type Box,
  type LabelRequest,
  type Obstacle,
} from "@/lib/labelLayout";

// Renderers for the non-graph "Picture it" diagrams. Every number drawn was
// computed by the backend (app/services/note_figures.py); these components
// only map it onto the page. Geometry uses ONE scale for x and y so shapes
// are true to scale, and every label goes through placeLabels so text never
// sits on a line, circle, dot or another label.

export const INK = "#1b1530";
export const PALETTE: Record<string, string> = {
  ink: INK,
  blue: "#1e6bff",
  pink: "#ff3d9a",
  magenta: "#d6006f",
  green: "#22a447",
  orange: "#f26b1d",
  purple: "#8b5cf6",
  teal: "#0f9d8f",
  red: "#e11d48",
  amber: "#d97706",
  slate: "#64748b",
};
const col = (name: string | undefined) => PALETTE[name ?? "ink"] ?? INK;
const W = 640;
const FONT = 13;

function fmt(v: number, dp = 3): string {
  const r = Math.round(v * 10 ** dp) / 10 ** dp;
  return String(r);
}

function niceStep(range: number, target: number): number {
  if (!Number.isFinite(range) || range <= 0) return 1;
  const rough = range / target;
  const mag = Math.pow(10, Math.floor(Math.log10(rough)));
  const r = rough / mag;
  return (r < 1.5 ? 1 : r < 3 ? 2 : r < 7 ? 5 : 10) * mag;
}

function ticks(min: number, max: number, target: number): number[] {
  const step = niceStep(max - min, target);
  const out: number[] = [];
  for (let v = Math.ceil(min / step - 1e-9) * step; v <= max + 1e-9; v += step) out.push(Math.round(v / step) * step);
  return out;
}

function Halo({ x, y, text, color = INK, size = FONT, weight = 600, anchor = "middle" }: {
  x: number; y: number; text: string; color?: string; size?: number; weight?: number; anchor?: "start" | "middle" | "end";
}) {
  return (
    <text x={x} y={y} fontSize={size} fontWeight={weight} fill={color} textAnchor={anchor} stroke="white" strokeWidth={4} strokeLinejoin="round" paintOrder="stroke">
      {text}
    </text>
  );
}

function Arrowheads({ id }: { id: string }) {
  return (
    <defs>
      {Object.entries(PALETTE).map(([name, c]) => (
        <marker key={name} id={`${id}-${name}`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0,0 L10,5 L0,10 z" fill={c} />
        </marker>
      ))}
    </defs>
  );
}

// ---------------------------------------------------------------- geometry

export function Geometry({ d }: { d: NoteDiagram }) {
  const uid = `geo${useId().replace(/:/g, "")}`;
  const g = d.geo!;
  const M = 40;
  let { x_min, x_max, y_min, y_max } = g;
  if (g.axes) {
    x_min = Math.floor(x_min) - 1;
    x_max = Math.ceil(x_max) + 1;
    y_min = Math.floor(y_min) - 1;
    y_max = Math.ceil(y_max) + 1;
  }
  const xr = Math.max(x_max - x_min, 1e-6);
  const yr = Math.max(y_max - y_min, 1e-6);
  const s = Math.min((W - 2 * M) / xr, (370 - 2 * M) / yr);
  const H = Math.max(yr * s + 2 * M, 150);
  const ox = (W - xr * s) / 2;
  const oy = (H - yr * s) / 2;
  const X = (x: number) => ox + (x - x_min) * s;
  const Y = (y: number) => H - oy - (y - y_min) * s;

  const pts = g.points.map((p) => ({ ...p, px: X(p.x), py: Y(p.y) }));
  const cx = pts.reduce((a, p) => a + p.px, 0) / Math.max(1, pts.length);
  const cy = pts.reduce((a, p) => a + p.py, 0) / Math.max(1, pts.length);

  const obstacles: Obstacle[] = [
    ...g.segments.map((sg) => ({ kind: "segment" as const, x1: X(sg.x1), y1: Y(sg.y1), x2: X(sg.x2), y2: Y(sg.y2) })),
    ...g.polygons.flatMap((pl) =>
      pl.points.map(([x, y], i) => {
        const [x2, y2] = pl.points[(i + 1) % pl.points.length];
        return { kind: "segment" as const, x1: X(x), y1: Y(y), x2: X(x2), y2: Y(y2) };
      })
    ),
    ...g.circles.map((c) => ({ kind: "circle" as const, cx: X(c.cx), cy: Y(c.cy), r: c.r * s })),
    ...pts.filter((p) => p.dot).map((p) => {
      const r = 4 * (p.size ?? 1);
      return { kind: "box" as const, box: { left: p.px - r, right: p.px + r, top: p.py - r, bottom: p.py + r } };
    }),
    ...(g.axes
      ? [
          { kind: "segment" as const, x1: X(x_min), y1: Y(0), x2: X(x_max), y2: Y(0) },
          { kind: "segment" as const, x1: X(0), y1: Y(y_min), x2: X(0), y2: Y(y_max) },
        ]
      : []),
  ];

  // angle marks: arc radius scales with the shorter arm
  const angleMarks = g.angles.map((a) => {
    const vx = X(a.x), vy = Y(a.y);
    const ax = X(a.ax), ay = Y(a.ay), bx = X(a.bx), by = Y(a.by);
    const l1 = Math.hypot(ax - vx, ay - vy), l2 = Math.hypot(bx - vx, by - vy);
    const u1 = [(ax - vx) / l1, (ay - vy) / l1], u2 = [(bx - vx) / l2, (by - vy) / l2];
    const r = Math.max(14, Math.min(30, 0.3 * Math.min(l1, l2)));
    const a1 = Math.atan2(u1[1], u1[0]);
    let delta = Math.atan2(u2[1], u2[0]) - a1;
    while (delta <= -Math.PI) delta += 2 * Math.PI;
    while (delta > Math.PI) delta -= 2 * Math.PI;
    let bis = [u1[0] + u2[0], u1[1] + u2[1]];
    const bl = Math.hypot(bis[0], bis[1]) || 1;
    bis = [bis[0] / bl, bis[1] / bl];
    return { a, vx, vy, u1, u2, r, delta, bis };
  });
  angleMarks.forEach((m) => obstacles.push({ kind: "circle", cx: m.vx, cy: m.vy, r: m.r }));

  const fixed: Box[] = g.texts.map((t) => boxAt(X(t.x), Y(t.y), t.text, FONT));
  const requests: LabelRequest[] = [];
  angleMarks.forEach((m, i) => {
    if (!m.a.label) return;
    const w = textWidth(m.a.label, FONT);
    const ext = Math.abs(m.bis[0]) * w / 2 + Math.abs(m.bis[1]) * 7;
    const cands = [6, 10, 16, 24, 34].map((d) => ({ x: m.vx + m.bis[0] * (m.r + d + ext), y: m.vy + m.bis[1] * (m.r + d + ext) }));
    requests.push({ id: `ang${i}`, text: m.a.label, fontSize: FONT, candidates: [...cands, ...ringCandidates(m.vx, m.vy, m.bis[0], m.bis[1], [m.r + 14, m.r + 26], w / 2)] });
  });
  g.segments.forEach((sg, i) => {
    if (!sg.label) return;
    const x1 = X(sg.x1), y1 = Y(sg.y1), x2 = X(sg.x2), y2 = Y(sg.y2);
    const len = Math.hypot(x2 - x1, y2 - y1);
    const t = [(x2 - x1) / len, (y2 - y1) / len];
    let n = [-t[1], t[0]];
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    if ((mx - cx) * n[0] + (my - cy) * n[1] < 0) n = [-n[0], -n[1]];
    const w = textWidth(sg.label, FONT);
    const ext = Math.abs(n[0]) * w / 2 + Math.abs(n[1]) * 7;
    const cands: { x: number; y: number }[] = [];
    for (const side of [1, -1]) {
      for (const along of [0, 0.18, -0.18, 0.32, -0.32]) {
        for (const d of [6, 12, 20, 30]) {
          cands.push({ x: mx + t[0] * along * len + side * n[0] * (d + ext), y: my + t[1] * along * len + side * n[1] * (d + ext) });
        }
      }
    }
    requests.push({ id: `seg${i}`, text: sg.label, fontSize: FONT, candidates: cands });
  });
  pts.forEach((p, i) => {
    if (!p.label) return;
    let ux = p.px - cx, uy = p.py - cy;
    const l = Math.hypot(ux, uy);
    if (l < 1e-6) { ux = 0; uy = -1; } else { ux /= l; uy /= l; }
    requests.push({ id: `pt${i}`, text: p.label, fontSize: FONT + 1, candidates: ringCandidates(p.px, p.py, ux, uy, [12, 18, 26, 36, 48], textWidth(p.label, FONT + 1) / 2) });
  });
  // Labels may sit outside the drawing area (outside the shape is where side
  // and vertex labels belong); the viewBox then grows to include them, so a
  // label is never pushed back onto the shape for lack of room.
  const labels = placeLabels(requests, obstacles, { left: -W, right: 2 * W, top: -H, bottom: 2 * H }, fixed);
  const extent = [
    ...labels.map((l) => l.box),
    ...fixed,
    ...pts.map((p) => ({ left: p.px - 6, right: p.px + 6, top: p.py - 6, bottom: p.py + 6 })),
    ...g.circles.map((c) => ({ left: X(c.cx) - c.r * s - 3, right: X(c.cx) + c.r * s + 3, top: Y(c.cy) - c.r * s - 3, bottom: Y(c.cy) + c.r * s + 3 })),
    ...(g.axes ? [{ left: X(x_min) - 30, right: X(x_max) + 8, top: Y(y_max) - 8, bottom: Y(y_min) + 20 }] : []),
  ];
  const vb = {
    left: Math.min(...extent.map((b) => b.left)) - 8,
    right: Math.max(...extent.map((b) => b.right)) + 8,
    top: Math.min(...extent.map((b) => b.top)) - 8,
    bottom: Math.max(...extent.map((b) => b.bottom)) + 8,
  };
  const labelColour = (id: string) => {
    const i = Number(id.replace(/\D/g, ""));
    if (id.startsWith("ang")) return col(g.angles[i].colour);
    if (id.startsWith("seg")) return g.segments[i].colour === "ink" ? INK : col(g.segments[i].colour);
    return INK;
  };

  const vbW = vb.right - vb.left;
  const vbH = vb.bottom - vb.top;

  // Axis numbers (axes mode) use whole-number steps and are left out where a
  // line, dot or label would run through them.
  const axisStep = Math.max(1, niceStep(Math.max(xr, yr), 12));
  const tickBlocked = (box: Box) =>
    labels.some((l) => boxesOverlap(l.box, box, 1)) || obstacles.some((o) => hits(o, box, 1));
  const xTickVals = g.axes ? ticks(x_min, x_max, 12).filter((t) => t !== 0 && t < x_max && Math.abs(t / axisStep - Math.round(t / axisStep)) < 1e-9) : [];
  const yTickVals = g.axes ? ticks(y_min, y_max, 12).filter((t) => t !== 0 && t < y_max && Math.abs(t / axisStep - Math.round(t / axisStep)) < 1e-9) : [];
  const xTicksShown = xTickVals.filter((t) => !tickBlocked(boxAt(X(t), Y(0) + 11, fmt(t), 10.5)));
  const yTicksShown = yTickVals.filter((t) => !tickBlocked(boxAt(X(0) - 7 - textWidth(fmt(t), 10.5) / 2, Y(t), fmt(t), 10.5)));
  return (
    <svg
      viewBox={`${vb.left} ${vb.top} ${vbW} ${vbH}`}
      className="mx-auto h-auto w-full"
      style={{ maxWidth: `${Math.min(100, (vbW / W) * 100 * 1.05)}%` }}
      role="img"
      aria-label={d.title || "Diagram"}
    >
      <Arrowheads id={uid} />
      {g.axes && (
        <g>
          {ticks(x_min, x_max, 12).map((t) => (
            <line key={`gx${t}`} x1={X(t)} y1={Y(y_min)} x2={X(t)} y2={Y(y_max)} stroke="#1e6bff" strokeOpacity={0.12} />
          ))}
          {ticks(y_min, y_max, 12).map((t) => (
            <line key={`gy${t}`} x1={X(x_min)} y1={Y(t)} x2={X(x_max)} y2={Y(t)} stroke="#1e6bff" strokeOpacity={0.12} />
          ))}
          <line x1={X(x_min)} y1={Y(0)} x2={X(x_max)} y2={Y(0)} stroke={INK} strokeWidth={1.5} markerEnd={`url(#${uid}-ink)`} />
          <line x1={X(0)} y1={Y(y_min)} x2={X(0)} y2={Y(y_max)} stroke={INK} strokeWidth={1.5} markerEnd={`url(#${uid}-ink)`} />
          {xTicksShown.map((t) => (
            <Halo key={`tx${t}`} x={X(t)} y={Y(0) + 15} text={fmt(t)} color="#64748b" size={10.5} weight={500} />
          ))}
          {yTicksShown.map((t) => (
            <Halo key={`ty${t}`} x={X(0) - 7} y={Y(t) + 4} text={fmt(t)} color="#64748b" size={10.5} weight={500} anchor="end" />
          ))}
          <Halo x={X(x_max) - 4} y={Y(0) - 8} text={d.x_label || "x"} size={12} anchor="end" />
          <Halo x={X(0) + 8} y={Y(y_max) + 12} text={d.y_label || "y"} size={12} anchor="start" />
        </g>
      )}

      {g.polygons.map((pl, i) => (
        <polygon key={`pl${i}`} points={pl.points.map(([x, y]) => `${X(x)},${Y(y)}`).join(" ")} fill={col(pl.colour)} fillOpacity={0.2} stroke="none" />
      ))}
      {g.circles.map((c, i) => (
        <circle key={`c${i}`} cx={X(c.cx)} cy={Y(c.cy)} r={c.r * s} fill="none" stroke={col(c.colour)} strokeWidth={2} strokeDasharray={c.dashed ? "7 5" : undefined} />
      ))}
      {g.segments.map((sg, i) => {
        const c = col(sg.colour);
        const arrow = sg.style === "arrow" || sg.style === "double_arrow";
        return (
          <line
            key={`s${i}`}
            x1={X(sg.x1)} y1={Y(sg.y1)} x2={X(sg.x2)} y2={Y(sg.y2)}
            stroke={c}
            strokeWidth={sg.style === "thick" ? 4 : arrow ? 2.5 : 2.25}
            strokeDasharray={sg.style === "dashed" ? "7 5" : undefined}
            strokeLinecap="round"
            markerEnd={arrow ? `url(#${uid}-${sg.colour in PALETTE ? sg.colour : "ink"})` : undefined}
            markerStart={sg.style === "double_arrow" ? `url(#${uid}-${sg.colour in PALETTE ? sg.colour : "ink"})` : undefined}
          />
        );
      })}
      {angleMarks.map((m, i) => {
        const c = col(m.a.colour);
        if (m.a.right) {
          const q = 12;
          const p1 = [m.vx + m.u1[0] * q, m.vy + m.u1[1] * q];
          const p2 = [p1[0] + m.u2[0] * q, p1[1] + m.u2[1] * q];
          const p3 = [m.vx + m.u2[0] * q, m.vy + m.u2[1] * q];
          return <path key={`a${i}`} d={`M ${p1[0]} ${p1[1]} L ${p2[0]} ${p2[1]} L ${p3[0]} ${p3[1]}`} fill="none" stroke={c} strokeWidth={1.75} />;
        }
        const start = [m.vx + m.u1[0] * m.r, m.vy + m.u1[1] * m.r];
        const end = [m.vx + m.u2[0] * m.r, m.vy + m.u2[1] * m.r];
        return (
          <path key={`a${i}`} d={`M ${start[0]} ${start[1]} A ${m.r} ${m.r} 0 0 ${m.delta > 0 ? 1 : 0} ${end[0]} ${end[1]}`} fill="none" stroke={c} strokeWidth={2} />
        );
      })}
      {pts.filter((p) => p.dot).map((p, i) => (
        <circle key={`p${i}`} cx={p.px} cy={p.py} r={3.75 * (p.size ?? 1)} fill={col(p.colour)} />
      ))}
      {g.texts.map((t, i) => (
        <Halo key={`t${i}`} x={X(t.x)} y={Y(t.y) + FONT * 0.36} text={t.text} color={col(t.colour)} />
      ))}
      {labels.map((l) => (
        <Halo key={l.id} x={l.x} y={l.y} text={l.text} color={labelColour(l.id)} size={l.id.startsWith("pt") ? FONT + 1 : FONT} weight={l.id.startsWith("pt") ? 700 : 600} />
      ))}
    </svg>
  );
}

// -------------------------------------------------------------------- venn

const VENN2 = {
  H: 300,
  circles: [
    { cx: 255, cy: 160, r: 115 },
    { cx: 385, cy: 160, r: 115 },
  ],
  names: [
    { x: 160, y: 34, anchor: "middle" as const },
    { x: 480, y: 34, anchor: "middle" as const },
  ],
  spots: { A: [195, 160], AB: [320, 160], B: [445, 160], none: [585, 280] } as Record<string, number[]>,
};
const VENN3 = {
  H: 372,
  circles: [
    { cx: 270, cy: 150, r: 100 },
    { cx: 370, cy: 150, r: 100 },
    { cx: 320, cy: 236.6, r: 100 },
  ],
  names: [
    { x: 150, y: 52, anchor: "middle" as const },
    { x: 490, y: 52, anchor: "middle" as const },
    { x: 452, y: 330, anchor: "start" as const },
  ],
  spots: { A: [208, 122], B: [432, 122], C: [320, 296], AB: [320, 104], AC: [252, 214], BC: [388, 214], ABC: [320, 180], none: [590, 352] } as Record<string, number[]>,
};

export function Venn({ d }: { d: NoteDiagram }) {
  const uid = `vn${useId().replace(/:/g, "")}`;
  const L = d.sets.length === 3 ? VENN3 : VENN2;
  const letters = "ABC".slice(0, d.sets.length);
  const inside = (key: string, i: number) => key.includes(letters[i]);
  return (
    <svg viewBox={`0 0 ${W} ${L.H}`} className="h-auto w-full" role="img" aria-label={d.title || "Venn diagram"}>
      <defs>
        {L.circles.map((c, i) => (
          <clipPath key={i} id={`${uid}-clip${i}`}>
            <circle cx={c.cx} cy={c.cy} r={c.r} />
          </clipPath>
        ))}
        {L.circles.map((c, i) => (
          <mask key={i} id={`${uid}-out${i}`}>
            <rect x={0} y={0} width={W} height={L.H} fill="white" />
            <circle cx={c.cx} cy={c.cy} r={c.r} fill="black" />
          </mask>
        ))}
      </defs>
      <rect x={6} y={6} width={W - 12} height={L.H - 12} rx={10} fill="white" stroke={INK} strokeWidth={2} />
      {d.shade_regions.map((key) => {
        // Shade exactly one region: clip to the circles it is in, mask out the circles it isn't in.
        let el = <rect x={6} y={6} width={W - 12} height={L.H - 12} fill={PALETTE.pink} fillOpacity={0.28} />;
        L.circles.forEach((_, i) => {
          el = key !== "none" && inside(key, i)
            ? <g clipPath={`url(#${uid}-clip${i})`}>{el}</g>
            : <g mask={`url(#${uid}-out${i})`}>{el}</g>;
        });
        return <g key={`sh${key}`}>{el}</g>;
      })}
      {L.circles.map((c, i) => (
        <circle key={i} cx={c.cx} cy={c.cy} r={c.r} fill="none" stroke={[PALETTE.blue, PALETTE.magenta, PALETTE.green][i]} strokeWidth={2.5} />
      ))}
      <Halo x={22} y={30} text="ξ" size={17} anchor="start" />
      {d.sets.map((name, i) => (
        <Halo key={name} x={L.names[i].x} y={L.names[i].y} text={name} color={[PALETTE.blue, PALETTE.magenta, PALETTE.green][i]} size={14} weight={700} anchor={L.names[i].anchor} />
      ))}
      {Object.entries(d.regions).map(([key, text]) => {
        const [x, y] = L.spots[key];
        const lines = text.length > 9 && text.includes(",") ? splitList(text) : [text];
        return (
          <g key={key}>
            {lines.map((line, j) => (
              <Halo key={j} x={x} y={y + 5 + (j - (lines.length - 1) / 2) * 16} text={line} size={14} />
            ))}
          </g>
        );
      })}
    </svg>
  );
}

function splitList(text: string): string[] {
  const parts = text.split(",").map((p) => p.trim());
  const half = Math.ceil(parts.length / 2);
  return [parts.slice(0, half).join(", ") + ",", parts.slice(half).join(", ")];
}

// -------------------------------------------------------------------- tree

interface LaidNode {
  node: TreeNode;
  depth: number;
  y: number;
  children: LaidNode[];
  leafIndex?: number;
}

function layoutTree(nodes: TreeNode[], depth: number, counter: { n: number }, gap: number): LaidNode[] {
  return nodes.map((node) => {
    if (node.children.length === 0) {
      const leafIndex = counter.n++;
      return { node, depth, y: leafIndex * gap, children: [], leafIndex };
    }
    const children = layoutTree(node.children, depth + 1, counter, gap);
    return { node, depth, y: (children[0].y + children[children.length - 1].y) / 2, children };
  });
}

function depthOf(nodes: TreeNode[]): number {
  return nodes.length === 0 ? 0 : 1 + Math.max(...nodes.map((n) => depthOf(n.children)));
}

export function Tree({ d }: { d: NoteDiagram }) {
  return d.tree_mode === "factor" ? <FactorTree d={d} /> : <ProbabilityTree d={d} />;
}

function ProbabilityTree({ d }: { d: NoteDiagram }) {
  const gap = 46;
  const counter = { n: 0 };
  const laid = layoutTree(d.tree, 1, counter, gap);
  const depth = depthOf(d.tree);
  const top = 26;
  const H = top + (counter.n - 1) * gap + 30;
  const leaves = d.tree_leaves;
  // the outcome column is as wide as its longest "path  P = p" text, so it is never cut off
  const outcomeW = Math.max(
    190,
    ...leaves.map((lf) => textWidth(`${lf.path.join(", ")}  P = ${lf.probability}`, 12.5) + 60)
  );
  const colW = (W - 30 - outcomeW) / depth;
  const X = (k: number) => 24 + k * colW;
  const rootY = top + (laid[0].y + laid[laid.length - 1].y) / 2;
  const out: JSX.Element[] = [];

  const draw = (nodes: LaidNode[], px: number, py: number) => {
    nodes.forEach((n, i) => {
      const x = X(n.depth);
      const y = top + n.y;
      const labelW = textWidth(n.node.label, FONT) + 14;
      out.push(<line key={`e${x}-${y}`} x1={px} y1={py} x2={x - labelW / 2} y2={y} stroke={INK} strokeWidth={1.75} />);
      // probability: above the branch for upper branches, below for lower ones
      const mx = (px + x - labelW / 2) / 2;
      const my = (py + y) / 2;
      const upper = i < nodes.length / 2 || (nodes.length % 2 === 1 && i === (nodes.length - 1) / 2 && y <= py);
      const slope = (y - py) / Math.max(1, x - labelW / 2 - px);
      const off = 11 + Math.abs(slope) * textWidth(n.node.prob, 12) * 0.5;
      out.push(<Halo key={`p${x}-${y}`} x={mx} y={upper ? my - off + 4 : my + off + 4} text={n.node.prob} color={PALETTE.magenta} size={12.5} weight={700} />);
      out.push(
        <g key={`n${x}-${y}`}>
          <rect x={x - labelW / 2} y={y - 12} width={labelW} height={24} rx={7} fill="#e8f0ff" stroke={PALETTE.blue} strokeWidth={1.5} />
          <text x={x} y={y + 4.5} fontSize={FONT} fontWeight={700} fill={INK} textAnchor="middle">{n.node.label}</text>
        </g>
      );
      if (n.children.length) draw(n.children, x + labelW / 2, y);
      else if (n.leafIndex !== undefined && leaves[n.leafIndex]) {
        const lf = leaves[n.leafIndex];
        out.push(
          <text key={`o${x}-${y}`} x={x + labelW / 2 + 14} y={y + 4.5} fontSize={12.5} fill={INK}>
            <tspan fontWeight={600}>{lf.path.join(", ")}</tspan>
            <tspan fill="#64748b">{"  "}P = </tspan>
            <tspan fontWeight={700} fill={PALETTE.magenta}>{lf.probability}</tspan>
          </text>
        );
      }
    });
  };
  draw(laid, X(0) + 4, rootY);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-auto w-full" role="img" aria-label={d.title || "Tree diagram"}>
      <circle cx={X(0) + 4} cy={rootY} r={4} fill={INK} />
      {out}
    </svg>
  );
}

function FactorTree({ d }: { d: NoteDiagram }) {
  const colW = 64;
  const rowH = 62;
  const counter = { n: 0 };
  // reuse the layout with "y" as the horizontal position
  const laid = layoutTree(d.tree, 0, counter, colW);
  const depth = depthOf(d.tree);
  const width = Math.max(240, counter.n * colW + 40);
  const H = depth * rowH + 10;
  const ox = (width - (counter.n - 1) * colW) / 2;
  const out: JSX.Element[] = [];
  const draw = (nodes: LaidNode[], parent: { x: number; y: number } | null) => {
    nodes.forEach((n) => {
      const x = ox + n.y;
      const y = 28 + n.depth * rowH;
      if (parent) out.push(<line key={`e${x}-${y}`} x1={parent.x} y1={parent.y + 14} x2={x} y2={y - 16} stroke={INK} strokeWidth={1.75} />);
      const prime = n.children.length === 0;
      out.push(
        <g key={`n${x}-${y}`}>
          {prime && <circle cx={x} cy={y - 4} r={16} fill="#ffe9f3" stroke={PALETTE.magenta} strokeWidth={2} />}
          <text x={x} y={y + 1} fontSize={15} fontWeight={700} fill={prime ? PALETTE.magenta : INK} textAnchor="middle" stroke="white" strokeWidth={prime ? 0 : 4} paintOrder="stroke">
            {n.node.label}
          </text>
        </g>
      );
      if (n.children.length) draw(n.children, { x, y });
    });
  };
  draw(laid, null);
  return (
    <svg viewBox={`0 0 ${width} ${H}`} className="mx-auto h-auto w-full" style={{ maxWidth: Math.min(W, width * 1.4) }} role="img" aria-label={d.title || "Factor tree"}>
      {out}
    </svg>
  );
}

// ------------------------------------------------------- axes for charts

interface Frame {
  X: (v: number) => number;
  Y: (v: number) => number;
  xt: number[];
  yt: number[];
  L: number;
  R: number;
  T: number;
  B: number;
  H: number;
}

function frame(xMin: number, xMax: number, yMin: number, yMax: number, H = 360, L = 60): Frame {
  const R = 18, T = 16, B = 50;
  const X = (v: number) => L + ((v - xMin) / (xMax - xMin)) * (W - L - R);
  const Y = (v: number) => H - B - ((v - yMin) / (yMax - yMin)) * (H - T - B);
  return { X, Y, xt: ticks(xMin, xMax, 10), yt: ticks(yMin, yMax, 7), L, R, T, B, H };
}

function Axes({ f, xLabel, yLabel, xTicks = true }: { f: Frame; xLabel: string; yLabel: string; xTicks?: boolean }) {
  return (
    <g>
      {f.yt.map((t) => (
        <g key={`y${t}`}>
          <line x1={f.L} y1={f.Y(t)} x2={W - f.R} y2={f.Y(t)} stroke="#1e6bff" strokeOpacity={0.1} />
          <text x={f.L - 7} y={f.Y(t) + 4} fontSize={11} textAnchor="end" fill="#475569">{fmt(t)}</text>
        </g>
      ))}
      {xTicks && f.xt.map((t) => (
        <g key={`x${t}`}>
          <line x1={f.X(t)} y1={f.T} x2={f.X(t)} y2={f.H - f.B} stroke="#1e6bff" strokeOpacity={0.1} />
          <text x={f.X(t)} y={f.H - f.B + 16} fontSize={11} textAnchor="middle" fill="#475569">{fmt(t)}</text>
        </g>
      ))}
      <line x1={f.L} y1={f.H - f.B} x2={W - f.R} y2={f.H - f.B} stroke={INK} strokeWidth={1.75} />
      <line x1={f.L} y1={f.T} x2={f.L} y2={f.H - f.B} stroke={INK} strokeWidth={1.75} />
      {xLabel && <text x={(f.L + W - f.R) / 2} y={f.H - 10} fontSize={12} textAnchor="middle" fill={INK} fontWeight={600}>{xLabel}</text>}
      {yLabel && (
        <text x={14} y={(f.T + f.H - f.B) / 2} fontSize={12} textAnchor="middle" fill={INK} fontWeight={600} transform={`rotate(-90 14 ${(f.T + f.H - f.B) / 2})`}>
          {yLabel}
        </text>
      )}
    </g>
  );
}

function padRange(lo: number, hi: number, frac = 0.08, includeZero = false): [number, number] {
  if (includeZero) {
    lo = Math.min(lo, 0);
    hi = Math.max(hi, 0);
  }
  const span = hi - lo || Math.abs(hi) || 1;
  const step = niceStep(span * (1 + 2 * frac), 8);
  return [Math.floor((lo - span * frac) / step) * step, Math.ceil((hi + span * frac) / step) * step];
}

// ----------------------------------------------------------------- scatter

export function Scatter({ d }: { d: NoteDiagram }) {
  const xs = d.xy.map((p) => p[0]);
  const ys = d.xy.map((p) => p[1]);
  const zero = d.connect;
  const [x0, x1] = padRange(Math.min(...xs), Math.max(...xs), 0.06, zero);
  const [y0, y1] = padRange(Math.min(...ys), Math.max(...ys), 0.08, zero);
  const xMin = zero ? Math.max(x0, Math.min(...xs) >= 0 ? 0 : x0) : x0;
  const yMin = zero ? 0 : y0;
  const f = frame(xMin, x1, yMin, y1);
  const sorted = [...d.xy].sort((a, b) => a[0] - b[0]);
  const fit = d.fit;
  const obstacles: Obstacle[] = d.xy.map(([x, y]) => ({ kind: "box", box: { left: f.X(x) - 5, right: f.X(x) + 5, top: f.Y(y) - 5, bottom: f.Y(y) + 5 } }));
  if (fit) obstacles.push({ kind: "segment", x1: f.X(xMin), y1: f.Y(fit.a + fit.b * xMin), x2: f.X(x1), y2: f.Y(fit.a + fit.b * x1) });
  sorted.slice(1).forEach((p, i) => d.connect && obstacles.push({ kind: "segment", x1: f.X(sorted[i][0]), y1: f.Y(sorted[i][1]), x2: f.X(p[0]), y2: f.Y(p[1]) }));
  const requests: LabelRequest[] = [];
  if (fit) {
    const text = `y = ${fmt(fit.a, 2)} ${fit.b < 0 ? "−" : "+"} ${fmt(Math.abs(fit.b), 2)}x`;
    const xs2 = [0.85, 0.75, 0.65, 0.3, 0.2].map((t) => xMin + t * (x1 - xMin));
    // clear the sloping line across the label's whole width, not just its centre
    const pxSlope = Math.abs((f.Y(fit.a + fit.b * x1) - f.Y(fit.a + fit.b * xMin)) / (f.X(x1) - f.X(xMin)));
    const lift = 12 + (pxSlope * textWidth(text, 12.5)) / 2;
    requests.push({
      id: "fit",
      text,
      fontSize: 12.5,
      candidates: xs2.flatMap((x) => [-lift, lift, -lift - 14, lift + 14].map((dy) => ({ x: f.X(x), y: f.Y(fit.a + fit.b * x) + dy }))),
    });
  }
  d.guides.forEach((g, i) => {
    const gx = d.guide_x[i];
    if (!g.label) return;
    const text = `${g.label} ≈ ${fmt(gx, 1)}`;
    const half = textWidth(text, 12) / 2;
    // beside its own reading line, near the x-axis, on whichever side and
    // height is clear of the other guides
    const cands: { x: number; y: number }[] = [];
    for (const row of [14, 32, 50, 68]) for (const side of [1, -1]) cands.push({ x: f.X(gx) + side * (half + 6), y: f.H - f.B - row });
    // else on its horizontal reading line, next to the y-axis
    for (const dy of [-11, 11]) cands.push({ x: f.L + half + 8, y: f.Y(g.y) + dy });
    requests.push({ id: `g${i}`, text, fontSize: 12, candidates: cands });
    obstacles.push({ kind: "segment", x1: f.L, y1: f.Y(g.y), x2: f.X(gx), y2: f.Y(g.y) }, { kind: "segment", x1: f.X(gx), y1: f.Y(g.y), x2: f.X(gx), y2: f.H - f.B });
  });
  const labels = placeLabels(requests, obstacles, { left: f.L + 2, right: W - f.R, top: f.T, bottom: f.H - f.B - 2 });
  return (
    <svg viewBox={`0 0 ${W} ${f.H}`} className="h-auto w-full" role="img" aria-label={d.title || "Scatter graph"}>
      <Axes f={f} xLabel={d.x_label} yLabel={d.y_label} />
      {d.connect && (
        <polyline points={sorted.map(([x, y]) => `${f.X(x)},${f.Y(y)}`).join(" ")} fill="none" stroke={PALETTE.blue} strokeWidth={2.5} strokeLinejoin="round" />
      )}
      {fit && (
        <line x1={f.X(xMin)} y1={f.Y(fit.a + fit.b * xMin)} x2={f.X(x1)} y2={f.Y(fit.a + fit.b * x1)} stroke={PALETTE.magenta} strokeWidth={2.5} clipPath="none" />
      )}
      {d.guides.map((g, i) => (
        <g key={`gd${i}`} stroke={PALETTE.orange} strokeWidth={1.75} strokeDasharray="6 4">
          <line x1={f.L} y1={f.Y(g.y)} x2={f.X(d.guide_x[i])} y2={f.Y(g.y)} />
          <line x1={f.X(d.guide_x[i])} y1={f.Y(g.y)} x2={f.X(d.guide_x[i])} y2={f.H - f.B} />
        </g>
      ))}
      {d.xy.map(([x, y], i) => (
        <circle key={i} cx={f.X(x)} cy={f.Y(y)} r={4.5} fill={d.connect ? PALETTE.blue : INK} stroke="white" strokeWidth={1} />
      ))}
      {labels.map((l) => (
        <Halo key={l.id} x={l.x} y={l.y} text={l.text} color={l.id === "fit" ? PALETTE.magenta : PALETTE.orange} size={l.id === "fit" ? 12.5 : 12} />
      ))}
    </svg>
  );
}

// --------------------------------------------------------------- bar chart

export function BarChart({ d }: { d: NoteDiagram }) {
  const bars = d.chart_bars;
  const max = Math.max(...bars.map((b) => b.value));
  const [, yMax] = padRange(0, max, 0.12, true);
  const f = frame(0, bars.length, 0, yMax, 340);
  const slot = (W - f.L - f.R) / bars.length;
  const bw = Math.min(56, slot * 0.7);
  const small = max < 1;
  const valueText = (v: number) => (small ? v.toFixed(v < 0.001 ? 5 : 4).replace(/^0/, "") : fmt(v, 2));
  const showValues = bars.length <= 16;
  return (
    <svg viewBox={`0 0 ${W} ${f.H}`} className="h-auto w-full" role="img" aria-label={d.title || "Bar chart"}>
      <Axes f={f} xLabel={d.x_label} yLabel={d.y_label} xTicks={false} />
      {bars.map((b, i) => {
        const x = f.L + slot * (i + 0.5);
        const hl = d.highlight.includes(b.label);
        const y = f.Y(b.value);
        const vt = valueText(b.value);
        const fits = textWidth(vt, 10.5) <= slot - 2;
        return (
          <g key={b.label}>
            <rect x={x - bw / 2} y={y} width={bw} height={f.H - f.B - y} fill={hl ? PALETTE.pink : PALETTE.blue} fillOpacity={hl ? 0.75 : 0.55} stroke={INK} strokeWidth={1.25} />
            {showValues && fits && <Halo x={x} y={y - 6} text={vt} size={10.5} weight={600} />}
            <text x={x} y={f.H - f.B + 16} fontSize={11.5} textAnchor="middle" fill={INK} fontWeight={600}>{b.label}</text>
          </g>
        );
      })}
    </svg>
  );
}

// ---------------------------------------------------------------- dot plot

export function DotPlot({ d }: { d: NoteDiagram }) {
  const all = d.series.flatMap((s) => s.data);
  const [lo, hi] = padRange(Math.min(...all), Math.max(...all), 0.06);
  const L = d.series.length > 1 ? 70 : 24;
  const R = 20;
  const X = (v: number) => L + ((v - lo) / (hi - lo)) * (W - L - R);
  const tks = ticks(lo, hi, 12);
  const rows = d.series.map((s, si) => {
    const counts = new Map<number, number>();
    const dots = s.data.map((v) => {
      const k = counts.get(v) ?? 0;
      counts.set(v, k + 1);
      return { v, k };
    });
    const stackH = Math.max(...counts.values()) * 15 + 12;
    const st = d.stats[si];
    const marks = d.show_stats.flatMap((name) => {
      if (!st) return [];
      if (name === "mode") return st.mode.map((m: number) => ({ name, v: m }));
      return [{ name, v: name === "mean" ? st.mean : st.median }];
    });
    const markColour: Record<string, string> = { mean: PALETTE.magenta, median: PALETTE.green, mode: PALETTE.orange };
    // stat labels below the line, spread over rows so none overlap
    const placed: { x: number; text: string; row: number; colour: string; v: number }[] = [];
    marks.forEach((m) => {
      const text = `${m.name} = ${fmt(m.v, 2)}`;
      const x = X(m.v);
      const w = textWidth(text, 11.5) + 8;
      let row = 0;
      while (placed.some((p) => p.row === row && Math.abs(p.x - x) < (w + textWidth(p.text, 11.5) + 8) / 2)) row++;
      placed.push({ x, text, row, colour: markColour[m.name], v: m.v });
    });
    const labelRows = placed.length ? Math.max(...placed.map((p) => p.row)) + 1 : 0;
    return { s, dots, stackH, placed, labelRows };
  });
  let y = 8;
  const blocks = rows.map((r) => {
    const top = y;
    const lineY = top + r.stackH;
    y = lineY + 30 + r.labelRows * 17 + 14;
    return { ...r, lineY };
  });
  const H = y;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-auto w-full" role="img" aria-label={d.title || "Dot plot"}>
      {blocks.map((b, bi) => (
        <g key={bi}>
          {d.series.length > 1 && <Halo x={L - 10} y={b.lineY - 4} text={b.s.label} anchor="end" />}
          <line x1={L - 6} y1={b.lineY} x2={W - R + 4} y2={b.lineY} stroke={INK} strokeWidth={1.75} />
          {tks.map((t) => (
            <g key={t}>
              <line x1={X(t)} y1={b.lineY} x2={X(t)} y2={b.lineY + 5} stroke={INK} />
              <text x={X(t)} y={b.lineY + 18} fontSize={11} textAnchor="middle" fill="#475569">{fmt(t)}</text>
            </g>
          ))}
          {b.dots.map((dot, i) => (
            <circle key={i} cx={X(dot.v)} cy={b.lineY - 9 - dot.k * 15} r={6} fill={PALETTE.blue} fillOpacity={0.8} stroke="white" strokeWidth={1} />
          ))}
          {b.placed.map((p, i) => (
            <g key={`m${i}`}>
              <path d={`M ${p.x} ${b.lineY + 22} l -5 8 l 10 0 z`} fill={p.colour} />
              <Halo x={p.x} y={b.lineY + 44 + p.row * 17} text={p.text} color={p.colour} size={11.5} />
            </g>
          ))}
        </g>
      ))}
      {d.x_label && <text x={(L + W - R) / 2} y={H - 2} fontSize={12} textAnchor="middle" fill={INK} fontWeight={600}>{d.x_label}</text>}
    </svg>
  );
}

// --------------------------------------------------------------- bar model

export function BarModel({ d }: { d: NoteDiagram }) {
  const hasRowLabels = d.model_rows.some((r) => r.label);
  const L = hasRowLabels ? Math.min(150, 16 + Math.max(...d.model_rows.map((r) => textWidth(r.label, 12.5)))) : 10;
  const R = 12;
  const maxTotal = Math.max(...d.row_totals);
  const unit = (W - L - R) / maxTotal;
  const rowH = 46;
  const H = d.model_rows.length * (rowH + 26) + 6;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-auto w-full" role="img" aria-label={d.title || "Bar model"}>
      {d.model_rows.map((row, ri) => {
        const y = 6 + ri * (rowH + 26);
        let x = L;
        return (
          <g key={ri}>
            {row.label && <Halo x={L - 10} y={y + rowH / 2 + 5} text={row.label} anchor="end" size={12.5} />}
            {row.parts.map((p, pi) => {
              const w = p.value * unit;
              const x0 = x;
              x += w;
              const c = col(p.colour);
              const fits = textWidth(p.label, 12.5) < w - 8;
              return (
                <g key={pi}>
                  <rect x={x0} y={y} width={w} height={rowH} fill={c} fillOpacity={0.2} stroke={c} strokeWidth={2} />
                  {p.label && fits && <Halo x={x0 + w / 2} y={y + rowH / 2 + 5} text={p.label} size={12.5} />}
                  {p.label && !fits && <Halo x={x0 + w / 2} y={y + rowH + 16} text={p.label} size={11} />}
                </g>
              );
            })}
          </g>
        );
      })}
    </svg>
  );
}
