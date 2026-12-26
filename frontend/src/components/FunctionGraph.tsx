import { useId } from "react";
import type { FunctionGraphSpec, PlottedCurve } from "@/lib/types";

// Full-width graphs use the larger canvas; `compact` (small multi-panel
// graphs) uses a smaller canvas at the same font size, so text stays
// readable when the graph is drawn at half width.
interface Dims {
  W: number;
  H: number;
  PAD: number;
}
const FULL: Dims = { W: 640, H: 420, PAD: 34 };
const COMPACT: Dims = { W: 340, H: 300, PAD: 24 };
const LABEL_H = 14;
const FONT_SIZE = 11.5;
const CHAR_W = FONT_SIZE * 0.56; // rough average glyph width for this sans font, used for collision boxes

// One curve colour per index — brand blue first (matches the rest of
// Logic's UI), then a small fixed palette for additional curves when a
// question asks to sketch several functions on the same axes (e.g.
// "sketch f(x) and g(x)"). Kept short and legible: this app caps a single
// sketch at 4 curves (see graph_service.py's _MAX_CURVES).
const CURVE_COLORS = ["stroke-brand-600", "stroke-rose-500", "stroke-emerald-600", "stroke-amber-500"];
const MARKER_COLORS = ["fill-brand-900", "fill-rose-700", "fill-emerald-800", "fill-amber-700"];
const SHADE_COLORS = ["fill-brand-500/20", "fill-rose-400/20", "fill-emerald-500/20", "fill-amber-400/25"];
const LEADER_COLORS = ["stroke-brand-900/40", "stroke-rose-700/40", "stroke-emerald-800/40", "stroke-amber-700/40"];

interface LabelCandidate {
  id: string;
  anchorX: number;
  anchorY: number;
  text: string;
  colorClass: string;
  preferAbove: boolean;
  weight: number; // lower placed first — most important features get first pick of position
  side?: boolean; // try left/right of the anchor first (labels for near-vertical lines)
  alts?: { x: number; y: number }[]; // other anchors to try if the first is crowded (curve names)
  fill?: string; // explicit text colour instead of colorClass
}

interface PlacedLabel extends LabelCandidate {
  x: number;
  y: number;
  width: number;
  offset: number; // distance from anchor, so a leader line is only drawn when it's actually needed
}

// Renders exactly the FunctionGraphSpec the backend computed with SymPy
// (see app/services/graph_service.py) — every curve point, root, turning
// point, and asymptote drawn here is data the backend derived directly
// from the question's function(s), never guessed by an LLM or by this
// component. Multiple `segments` per curve are drawn as separate paths so
// a function with a vertical asymptote (e.g. 1/(x-2)) renders as
// disconnected branches instead of one spurious line straight across the
// gap; multiple `curves` share one set of axes for "sketch f and g" style
// questions.
//
// Every coordinate label lives directly on the plot (never in a separate
// list) — `layoutLabels` below greedily nudges each one above/below/
// sideways from its point, in priority order, until it finds a position
// that doesn't collide with any label already placed, so a crowded sketch
// (e.g. two curves' vertices sitting close together) stays readable
// instead of stacking text on top of itself.
// Optional overlays used by Newton's notes diagrams (see NoteDiagramView):
// shaded regions (polygons the backend computed), dashed curves (a boundary
// not included in an inequality), and extra labelled points (marked points
// and intersections). Logic's solve view passes none of these.
export interface GraphExtras {
  shades?: { points: number[][]; label: string }[];
  dashed?: number[];
  points?: { x: number; y: number; label: string }[];
  // straight overlay lines (gradient triangles, iteration staircases, ...)
  lines?: { x1: number; y1: number; x2: number; y2: number; label: string; dashed: boolean; arrow: boolean; colour: string }[];
}

const LINE_COLOURS: Record<string, string> = {
  ink: "#1b1530", blue: "#1e6bff", pink: "#ff3d9a", magenta: "#d6006f", green: "#22a447", orange: "#f26b1d",
  purple: "#8b5cf6", teal: "#0f9d8f", red: "#e11d48", amber: "#d97706", slate: "#64748b",
};

export default function FunctionGraph({
  spec,
  extras,
  compact = false,
}: {
  spec: FunctionGraphSpec;
  extras?: GraphExtras;
  compact?: boolean;
}) {
  const clipId = `fg-clip-${useId().replace(/:/g, "")}`;
  const { x_min, x_max, y_min, y_max, curves } = spec;
  const dims = compact ? COMPACT : FULL;
  const { W: WIDTH, H: HEIGHT, PAD } = dims;
  const PLOT_W = WIDTH - PAD * 2;
  const PLOT_H = HEIGHT - PAD * 2;

  const toPx = (x: number) => PAD + ((x - x_min) / (x_max - x_min)) * PLOT_W;
  const toPy = (y: number) => PAD + PLOT_H - ((y - y_min) / (y_max - y_min)) * PLOT_H;

  const xTicks = spec.x_degrees ? degreeTicks(x_min, x_max) : ticks(x_min, x_max, compact ? 5 : 8);
  const fmtX = (x: number) => (spec.x_degrees ? `${fmt(x)}°` : fmt(x));
  const yTicks = ticks(y_min, y_max, compact ? 5 : 8);
  const xAxisY = 0 >= y_min && 0 <= y_max ? toPy(0) : null;
  const yAxisX = 0 >= x_min && 0 <= x_max ? toPx(0) : null;
  const multi = curves.length > 1;

  // Skip extra points that coincide with a feature the curve already labels
  // (a root, turning point or intercept), so labels don't stack up.
  const featureXY = curves.flatMap((c) => [...c.roots, ...c.turning_points, ...(c.y_intercept ? [c.y_intercept] : [])]);
  const extraPoints = (extras?.points ?? [])
    .filter((p) => inView(p, x_min, x_max, y_min, y_max))
    .filter((p) => !featureXY.some((f) => Math.abs(f.x - p.x) < 1e-3 && Math.abs(f.y - p.y) < 1e-3))
    .filter((p, i, all) => all.findIndex((q) => Math.abs(q.x - p.x) < 1e-3 && Math.abs(q.y - p.y) < 1e-3) === i);
  const candidates = [
    // Notes diagrams (extras set) keep labels short — coordinates only — and
    // label a point shared by several curves once; Logic's view is unchanged.
    ...dedupeLabels(
      curves.flatMap((curve, i) =>
        buildLabelCandidates(curve, i, multi, toPx, toPy, x_min, x_max, y_min, y_max, !extras)
      ),
      !!extras
    ),
    ...extraPoints.map(
      (p, i): LabelCandidate => ({
        id: `xp-${i}`,
        anchorX: toPx(p.x),
        anchorY: toPy(p.y),
        text: p.label,
        colorClass: "fill-slate-900",
        preferAbove: true,
        weight: 0,
      })
    ),
    ...(extras?.lines ?? [])
      .map((l, i): LabelCandidate | null =>
        l.label
          ? {
              id: `ln-${i}`,
              anchorX: (toPx(l.x1) + toPx(l.x2)) / 2,
              anchorY: (toPy(l.y1) + toPy(l.y2)) / 2,
              text: l.label,
              colorClass: "fill-slate-900",
              preferAbove: true,
              side: Math.abs(toPx(l.x2) - toPx(l.x1)) < Math.abs(toPy(l.y2) - toPy(l.y1)),
              fill: LINE_COLOURS[l.colour] ?? LINE_COLOURS.ink,
              weight: 0.5,
            }
          : null
      )
      .filter((c): c is LabelCandidate => c !== null),
  ];
  const tickObstacles: Box[] = [
    ...(xAxisY !== null
      ? xTicks
          .filter((x) => x !== 0)
          .map((x): Box => {
            const w = String(fmt(x)).length * CHAR_W + 4;
            return { left: toPx(x) - w / 2, right: toPx(x) + w / 2, top: xAxisY + 16 - LABEL_H, bottom: xAxisY + 16 };
          })
      : []),
    ...(yAxisX !== null
      ? yTicks
          .filter((y) => y !== 0)
          .map((y): Box => {
            const w = String(fmt(y)).length * CHAR_W + 4;
            return { left: yAxisX - 8 - w, right: yAxisX - 8, top: toPy(y) - LABEL_H + 4, bottom: toPy(y) + 4 };
          })
      : []),
  ];
  // Curves, axes and asymptotes are obstacles too, so labels are placed
  // clear of the lines wherever there's room.
  const lineObstacles: Box[] = [
    ...curves.flatMap((c) =>
      c.segments.flatMap((seg) =>
        seg
          .filter((_, k) => k % 3 === 0)
          .map(([x, y]) => ({ left: toPx(x) - 2, right: toPx(x) + 2, top: toPy(y) - 2, bottom: toPy(y) + 2 }))
      )
    ),
    ...curves.flatMap((c) =>
      c.asymptotes.map((a) =>
        a.kind === "vertical"
          ? { left: toPx(a.value) - 2, right: toPx(a.value) + 2, top: PAD, bottom: PAD + PLOT_H }
          : { left: PAD, right: PAD + PLOT_W, top: toPy(a.value) - 2, bottom: toPy(a.value) + 2 }
      )
    ),
    ...(extras?.lines ?? []).flatMap((l) => {
      const n = Math.max(2, Math.ceil(Math.hypot(toPx(l.x2) - toPx(l.x1), toPy(l.y2) - toPy(l.y1)) / 6));
      return Array.from({ length: n + 1 }, (_, k) => {
        const px = toPx(l.x1 + ((l.x2 - l.x1) * k) / n);
        const py = toPy(l.y1 + ((l.y2 - l.y1) * k) / n);
        return { left: px - 2, right: px + 2, top: py - 2, bottom: py + 2 };
      });
    }),
    ...(xAxisY !== null ? [{ left: PAD, right: PAD + PLOT_W, top: xAxisY - 1.5, bottom: xAxisY + 1.5 }] : []),
    ...(yAxisX !== null ? [{ left: yAxisX - 1.5, right: yAxisX + 1.5, top: PAD, bottom: PAD + PLOT_H }] : []),
    // the dots themselves (notes diagrams), so no label covers a marked point
    ...(extras
      ? [...featureXY, ...extraPoints]
          .filter((p) => inView(p, x_min, x_max, y_min, y_max))
          .map((p) => ({ left: toPx(p.x) - 6, right: toPx(p.x) + 6, top: toPy(p.y) - 6, bottom: toPy(p.y) + 6 }))
      : []),
  ];
  const labels = layoutLabels(candidates, tickObstacles, lineObstacles, dims);

  // Notes diagrams: a tick number that a curve, line, dot or label would run
  // through is left out (its grid line still shows) rather than drawn with
  // something on top of it. Logic's view keeps every tick as before.
  const drawn: Box[] = extras
    ? [
        ...curves.flatMap((c) =>
          c.segments.flatMap((seg) =>
            seg.map(([x, y]) => ({ left: toPx(x) - 1.5, right: toPx(x) + 1.5, top: toPy(y) - 1.5, bottom: toPy(y) + 1.5 }))
          )
        ),
        ...lineObstacles.filter((b) => b.right - b.left < PLOT_W - 1 && b.bottom - b.top < PLOT_H - 1),
        ...[...featureXY, ...extraPoints]
          .filter((p) => inView(p, x_min, x_max, y_min, y_max))
          .map((p) => ({ left: toPx(p.x) - 6, right: toPx(p.x) + 6, top: toPy(p.y) - 6, bottom: toPy(p.y) + 6 })),
        ...labels.map((l) => boxOf(l.x, l.y, l.width)),
        ...labels.flatMap((l) => {
          const end = l.offset > 16 ? leaderEnd(l) : null;
          if (!end) return [];
          return Array.from({ length: 21 }, (_, k) => {
            const px = l.anchorX + ((end.x - l.anchorX) * k) / 20;
            const py = l.anchorY + ((end.y - l.anchorY) * k) / 20;
            return { left: px - 1, right: px + 1, top: py - 1, bottom: py + 1 };
          });
        }),
      ]
    : [];
  // A leader that would cut through another label is left out; the label
  // still sits beside its point.
  const leaderClear = (l: PlacedLabel, end: { x: number; y: number }) =>
    !extras ||
    !labels.some(
      (o) =>
        o.id !== l.id &&
        Array.from({ length: 21 }, (_, k) => k / 20).some((t) =>
          overlaps(boxOf(o.x, o.y, o.width), {
            left: l.anchorX + (end.x - l.anchorX) * t,
            right: l.anchorX + (end.x - l.anchorX) * t,
            top: l.anchorY + (end.y - l.anchorY) * t,
            bottom: l.anchorY + (end.y - l.anchorY) * t,
          }, 1)
        )
    );
  const tickClear = (box: Box) => !drawn.some((b) => overlaps(box, b, 0));
  // a tick number where a dashed asymptote crosses the axis would sit on the
  // line; the asymptote's own label ("y = −2") already gives that value
  const onAsymptote = (kind: "vertical" | "horizontal", v: number) =>
    curves.some((c) => c.asymptotes.some((a) => a.kind === kind && Math.abs(a.value - v) < 1e-9));
  const showXTick = (x: number) => {
    const w = String(fmt(x)).length * CHAR_W + 2;
    if (onAsymptote("vertical", x)) return false;
    return xAxisY === null || tickClear({ left: toPx(x) - w / 2, right: toPx(x) + w / 2, top: xAxisY + 6, bottom: xAxisY + 17 });
  };
  const showYTick = (y: number) => {
    const w = String(fmt(y)).length * CHAR_W + 2;
    if (onAsymptote("horizontal", y)) return false;
    return yAxisX === null || tickClear({ left: yAxisX - 8 - w, right: yAxisX - 8, top: toPy(y) - 5, bottom: toPy(y) + 5 });
  };

  // Long tick numbers (e.g. 16000 on a y-axis at the left edge) would be cut
  // off by the canvas edge; widen the viewBox just enough to show them whole.
  const yTickW = yAxisX === null ? 0 : Math.max(0, ...yTicks.filter((y) => y !== 0).map((y) => String(fmt(y)).length * CHAR_W));
  const xTickHalf = xAxisY === null ? 0 : Math.max(0, ...xTicks.filter((x) => x !== 0).map((x) => toPx(x) + (String(fmt(x)).length * CHAR_W) / 2 + 2 - WIDTH));
  const vx = yAxisX === null ? 0 : Math.min(0, yAxisX - 8 - yTickW - 4);
  const vw = WIDTH - vx + Math.max(0, xTickHalf);

  return (
    <svg
      viewBox={`${vx} 0 ${vw} ${HEIGHT}`}
      className="h-auto w-full"
      role="img"
      aria-label={`Graph of ${curves.map((c) => `y = ${c.expression}`).join(" and ")}`}
    >
      {xTicks.map((x) => (
        <line key={`gx${x}`} x1={toPx(x)} y1={PAD} x2={toPx(x)} y2={PAD + PLOT_H} className="stroke-brand-500/10" strokeWidth={1} />
      ))}
      {yTicks.map((y) => (
        <line key={`gy${y}`} x1={PAD} y1={toPy(y)} x2={PAD + PLOT_W} y2={toPy(y)} className="stroke-brand-500/10" strokeWidth={1} />
      ))}

      <defs>
        <clipPath id={clipId}>
          <rect x={PAD} y={PAD} width={PLOT_W} height={PLOT_H} />
        </clipPath>
      </defs>
      {(extras?.shades ?? []).map((shade, i) => (
        <polygon
          key={`shade${i}`}
          points={shade.points.map(([x, y]) => `${toPx(x).toFixed(2)},${toPy(y).toFixed(2)}`).join(" ")}
          className={SHADE_COLORS[i % SHADE_COLORS.length]}
          clipPath={`url(#${clipId})`}
        />
      ))}

      {xAxisY !== null && <line x1={PAD} y1={xAxisY} x2={PAD + PLOT_W} y2={xAxisY} className="stroke-slate-800" strokeWidth={1.75} />}
      {yAxisX !== null && <line x1={yAxisX} y1={PAD} x2={yAxisX} y2={PAD + PLOT_H} className="stroke-slate-800" strokeWidth={1.75} />}
      {xAxisY !== null &&
        xTicks
          .filter((x) => x !== 0 && showXTick(x))
          .map((x) => (
            <text key={`xt${x}`} x={toPx(x)} y={xAxisY + 16} fontSize={11} className="fill-slate-500" textAnchor="middle" stroke="white" strokeWidth={3} strokeLinejoin="round" paintOrder="stroke">
              {fmtX(x)}
            </text>
          ))}
      {yAxisX !== null &&
        yTicks
          .filter((y) => y !== 0 && showYTick(y))
          .map((y) => (
            <text key={`yt${y}`} x={yAxisX - 8} y={toPy(y) + 4} fontSize={11} className="fill-slate-500" textAnchor="end" stroke="white" strokeWidth={3} strokeLinejoin="round" paintOrder="stroke">
              {fmt(y)}
            </text>
          ))}

      <g clipPath={`url(#${clipId})`}>
      {curves.map((curve, i) => (
        <CurvePlot key={curve.label} curve={curve} index={i} dashed={extras?.dashed?.includes(i) ?? false} compact={compact} toPx={toPx} toPy={toPy} x_min={x_min} x_max={x_max} y_min={y_min} y_max={y_max} />
      ))}
      </g>

      {(extras?.lines ?? []).length > 0 && (
        <defs>
          {Object.entries(LINE_COLOURS).map(([name, c]) => (
            <marker key={name} id={`${clipId}-arr-${name}`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
              <path d="M0,0 L10,5 L0,10 z" fill={c} />
            </marker>
          ))}
        </defs>
      )}
      {(extras?.lines ?? []).map((l, i) => (
        <line
          key={`ol${i}`}
          x1={toPx(l.x1)}
          y1={toPy(l.y1)}
          x2={toPx(l.x2)}
          y2={toPy(l.y2)}
          stroke={LINE_COLOURS[l.colour] ?? LINE_COLOURS.ink}
          strokeWidth={2}
          strokeDasharray={l.dashed ? "6 4" : undefined}
          markerEnd={l.arrow ? `url(#${clipId}-arr-${l.colour in LINE_COLOURS ? l.colour : "ink"})` : undefined}
        />
      ))}

      {extraPoints.map((p, i) => (
        <circle key={`xpm${i}`} cx={toPx(p.x)} cy={toPy(p.y)} r={5.5} className="fill-notes-magenta stroke-white" strokeWidth={1.5} />
      ))}

      {labels.map((label) => {
        const end = leaderEnd(label);
        return (
        <g key={label.id}>
          {label.offset > 16 && end && leaderClear(label, end) && (
            <line
              x1={label.anchorX}
              y1={label.anchorY}
              x2={end.x}
              y2={end.y}
              className={LEADER_COLORS[colorIndex(label.colorClass)]}
              strokeWidth={1}
            />
          )}
          <text
            x={label.x}
            y={label.y}
            fontSize={FONT_SIZE}
            fontWeight={600}
            className={label.fill ? undefined : label.colorClass}
            fill={label.fill}
            textAnchor="middle"
            stroke="white"
            strokeWidth={4}
            strokeLinejoin="round"
            paintOrder="stroke"
          >
            {label.text}
          </text>
        </g>
        );
      })}
    </svg>
  );
}

// How close (in canvas units) a curve may be drawn to one of its asymptotes.
// Branches stop this far short so they visibly approach — never appear to
// touch — the dashed line, as in a hand-drawn textbook sketch. Only the
// ends of a branch are trimmed; every point still drawn lies on the curve.
const ASYMPTOTE_GAP = { full: 8, compact: 7 };

function trimNearAsymptotes(
  segment: number[][],
  asymptotes: PlottedCurve["asymptotes"],
  toPx: (x: number) => number,
  toPy: (y: number) => number,
  gap: number
): number[][] {
  if (asymptotes.length === 0) return segment;
  // A curve shooting up a vertical asymptote is cut a little short of it;
  // a tail levelling off towards a horizontal one keeps going until it is
  // almost on the line, so it visibly approaches it without touching.
  const near = ([x, y]: number[]) =>
    asymptotes.some((a) =>
      a.kind === "vertical" ? Math.abs(toPx(x) - toPx(a.value)) < gap : Math.abs(toPy(y) - toPy(a.value)) < 3
    );
  let start = 0;
  let end = segment.length;
  while (start < end && near(segment[start])) start++;
  while (end > start && near(segment[end - 1])) end--;
  return segment.slice(start, end);
}

function CurvePlot({
  curve,
  index,
  dashed = false,
  compact = false,
  toPx,
  toPy,
  x_min,
  x_max,
  y_min,
  y_max,
}: {
  curve: PlottedCurve;
  index: number;
  dashed?: boolean;
  compact?: boolean;
  toPx: (x: number) => number;
  toPy: (y: number) => number;
  x_min: number;
  x_max: number;
  y_min: number;
  y_max: number;
}) {
  const strokeClass = CURVE_COLORS[index % CURVE_COLORS.length];
  const markerClass = MARKER_COLORS[index % MARKER_COLORS.length];
  const gap = compact ? ASYMPTOTE_GAP.compact : ASYMPTOTE_GAP.full;
  const segments = curve.segments
    .map((seg) => trimNearAsymptotes(seg, curve.asymptotes, toPx, toPy, gap))
    .filter((seg) => seg.length >= 2);

  return (
    <g>
      {curve.asymptotes.map((a, i) =>
        a.kind === "vertical" ? (
          <line key={`av${index}-${i}`} x1={toPx(a.value)} y1={toPy(y_max)} x2={toPx(a.value)} y2={toPy(y_min)} className="stroke-rose-400" strokeWidth={compact ? 1.25 : 1.5} strokeDasharray="6 5" />
        ) : (
          <line key={`ah${index}-${i}`} x1={toPx(x_min)} y1={toPy(a.value)} x2={toPx(x_max)} y2={toPy(a.value)} className="stroke-rose-400" strokeWidth={compact ? 1.25 : 1.5} strokeDasharray="6 5" />
        )
      )}

      {segments.map((segment, i) => (
        <path
          key={`seg${index}-${i}`}
          d={segment.map(([x, y], j) => `${j === 0 ? "M" : "L"} ${toPx(x).toFixed(2)} ${toPy(y).toFixed(2)}`).join(" ")}
          fill="none"
          className={strokeClass}
          strokeWidth={compact ? 2.5 : 3.5}
          strokeDasharray={dashed ? "10 7" : undefined}
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      ))}

      {curve.y_intercept && inView(curve.y_intercept, x_min, x_max, y_min, y_max) && (
        <circle cx={toPx(curve.y_intercept.x)} cy={toPy(curve.y_intercept.y)} r={5} className={markerClass} />
      )}

      {curve.roots
        .filter((r) => inView(r, x_min, x_max, y_min, y_max))
        .map((root) => (
          <circle key={`root-${index}-${root.label}`} cx={toPx(root.x)} cy={toPy(root.y)} r={5} className={markerClass} />
        ))}

      {curve.turning_points
        .filter((t) => inView(t, x_min, x_max, y_min, y_max))
        .map((point) => (
          <circle key={`tp-${index}-${point.label}`} cx={toPx(point.x)} cy={toPy(point.y)} r={6} className="fill-amber-400 stroke-slate-900" strokeWidth={2} />
        ))}
    </g>
  );
}

function buildLabelCandidates(
  curve: PlottedCurve,
  index: number,
  multi: boolean,
  toPx: (x: number) => number,
  toPy: (y: number) => number,
  x_min: number,
  x_max: number,
  y_min: number,
  y_max: number,
  prefixFeatures = true
): LabelCandidate[] {
  const colorClass = MARKER_COLORS[index % MARKER_COLORS.length];
  const prefix = multi && prefixFeatures ? `${curve.label} ` : "";
  const candidates: LabelCandidate[] = [];

  curve.turning_points
    .filter((t) => inView(t, x_min, x_max, y_min, y_max))
    .forEach((t, i) => {
      candidates.push({
        id: `tp-${index}-${i}`,
        anchorX: toPx(t.x),
        anchorY: toPy(t.y),
        text: prefix + t.label,
        colorClass: "fill-slate-900",
        preferAbove: t.label.includes("max"),
        weight: 0,
      });
    });

  if (curve.y_intercept && inView(curve.y_intercept, x_min, x_max, y_min, y_max)) {
    candidates.push({
      id: `yi-${index}`,
      anchorX: toPx(curve.y_intercept.x),
      anchorY: toPy(curve.y_intercept.y),
      text: prefix + curve.y_intercept.label,
      colorClass,
      preferAbove: true,
      weight: 1,
    });
  }

  curve.roots
    .filter((r) => inView(r, x_min, x_max, y_min, y_max))
    .forEach((r, i) => {
      candidates.push({
        id: `root-${index}-${i}`,
        anchorX: toPx(r.x),
        anchorY: toPy(r.y),
        text: prefix + r.label,
        colorClass,
        preferAbove: false,
        weight: 2,
      });
    });

  curve.asymptotes.forEach((a, i) => {
    const anchor =
      a.kind === "vertical" ? { x: toPx(a.value), y: toPy(y_max) } : { x: toPx(x_max), y: toPy(a.value) };
    candidates.push({
      id: `as-${index}-${i}`,
      anchorX: anchor.x,
      anchorY: anchor.y,
      text: prefix + a.label,
      colorClass: "fill-rose-600",
      preferAbove: a.kind === "vertical",
      weight: 3,
    });
  });

  // The curve's own name (f(x), g(x), ...) — placed near the rightmost
  // visible point of its longest segment so it reads like a normal
  // textbook curve label, not tucked away in a legend elsewhere.
  const longest = curve.segments
    .map((seg) => seg.filter(([x, y]) => inView({ x, y }, x_min, x_max, y_min, y_max)))
    .reduce((best, seg) => (seg.length > best.length ? seg : best), [] as number[][]);
  if (longest.length > 0 && multi) {
    const [px, py] = longest[longest.length - 1];
    // further back along the curve, in case the end is crowded by other curves
    const alts = [0.85, 0.7, 0.55, 0.4, 0.25].map((t) => {
      const [ax, ay] = longest[Math.floor(t * (longest.length - 1))];
      return { x: toPx(ax), y: toPy(ay) };
    });
    candidates.push({
      id: `name-${index}`,
      anchorX: toPx(px),
      anchorY: toPy(py),
      text: curve.label,
      colorClass,
      preferAbove: py >= 0,
      weight: -1, // curve names get first pick — most important for orientation
      alts: prefixFeatures ? undefined : alts,
    });
  }

  return candidates;
}

// Drops a label whose text repeats one already kept (e.g. two curves both
// crossing (2, 0), or sharing the asymptote x = 0). Curve names are kept.
function dedupeLabels(candidates: LabelCandidate[], enabled: boolean): LabelCandidate[] {
  if (!enabled) return candidates;
  const seen = new Set<string>();
  return candidates.filter((c) => {
    if (c.id.startsWith("name-")) return true;
    if (seen.has(c.text)) return false;
    seen.add(c.text);
    return true;
  });
}

interface Box {
  left: number;
  right: number;
  top: number;
  bottom: number;
}

function overlaps(a: Box, b: Box, pad = 3): boolean {
  return !(a.right < b.left - pad || a.left > b.right + pad || a.bottom < b.top - pad || a.top > b.bottom + pad);
}

function boxOf(x: number, y: number, width: number): Box {
  return { left: x - width / 2, right: x + width / 2, top: y - LABEL_H, bottom: y };
}

function layoutLabels(
  candidates: LabelCandidate[],
  fixedObstacles: Box[],
  lineObstacles: Box[],
  { W: WIDTH, H: HEIGHT, PAD }: Dims
): PlacedLabel[] {
  const ordered = [...candidates].sort((a, b) => a.weight - b.weight);
  const boxes: Box[] = [...fixedObstacles]; // tick labels etc. — collided against, but never themselves moved
  const placed: PlacedLabel[] = [];
  const upOffsets = [14, 26, 38, 50, 62, 74, 86];
  const downOffsets = [14, 26, 38, 50, 62, 74, 86];

  for (const c of ordered) {
    const width = c.text.length * CHAR_W + 6;
    const sequence: { dx: number; dy: number }[] = [];
    if (c.side) {
      for (const gap of [10, 20, 32, 46]) {
        for (const dir of [1, -1]) sequence.push({ dx: dir * (width / 2 + gap), dy: LABEL_H / 2 - 1 });
      }
    }
    const primary = c.preferAbove ? upOffsets.map((o) => -o) : downOffsets.map((o) => o);
    const secondary = c.preferAbove ? downOffsets.map((o) => o) : upOffsets.map((o) => -o);
    for (const dy of primary) sequence.push({ dx: 0, dy });
    for (const dy of secondary) sequence.push({ dx: 0, dy });
    // last resort: try every vertical tier again shifted sideways
    for (const dy of [...primary, ...secondary]) {
      for (const dx of [width * 0.8, -width * 0.8, width * 1.5, -width * 1.5]) sequence.push({ dx, dy });
    }

    // Score each position: overlapping another label is far worse than
    // grazing a line (which the label's white outline keeps readable); take
    // the first clear position, else the least-bad one.
    let chosen = { x: c.anchorX, y: c.anchorY + primary[0] };
    let anchor = { x: c.anchorX, y: c.anchorY };
    let best = Infinity;
    search: for (const a of [{ x: c.anchorX, y: c.anchorY }, ...(c.alts ?? [])]) {
      for (const { dx, dy } of sequence) {
        const x = clamp(a.x + dx, PAD + width / 2 + 2, WIDTH - PAD - width / 2 - 2);
        const y = clamp(a.y + dy, PAD + LABEL_H, HEIGHT - PAD - 2);
        const box = boxOf(x, y, width);
        const score =
          boxes.filter((b) => overlaps(box, b)).length * 100 + lineObstacles.filter((b) => overlaps(box, b, 1)).length;
        if (score < best) {
          best = score;
          chosen = { x, y };
          anchor = a;
        }
        if (score === 0) break search;
      }
    }

    const offset = Math.hypot(chosen.x - anchor.x, chosen.y - anchor.y);
    boxes.push(boxOf(chosen.x, chosen.y, width));
    placed.push({ ...c, anchorX: anchor.x, anchorY: anchor.y, x: chosen.x, y: chosen.y, width, offset });
  }
  return placed;
}

// Where a leader line from a label's anchor should stop: just outside the
// label's text box, so the line never runs into the words it points from.
function leaderEnd(label: PlacedLabel): { x: number; y: number } | null {
  const pad = 3;
  const b = boxOf(label.x, label.y, label.width);
  const L = b.left - pad, R = b.right + pad, T = b.top - pad, B = b.bottom + pad;
  const cx = (b.left + b.right) / 2, cy = (b.top + b.bottom) / 2;
  const dx = cx - label.anchorX, dy = cy - label.anchorY;
  // smallest t in (0, 1] at which the ray from the anchor enters the padded box
  let tEnter = 0;
  for (const [p, q] of [[-dx, label.anchorX - L], [dx, R - label.anchorX], [-dy, label.anchorY - T], [dy, B - label.anchorY]]) {
    if (p < 0) tEnter = Math.max(tEnter, q / p);
  }
  if (tEnter <= 0.05) return null; // anchor is (almost) inside the box: no leader needed
  return { x: label.anchorX + dx * tEnter, y: label.anchorY + dy * tEnter };
}

function colorIndex(fillClass: string): number {
  const i = MARKER_COLORS.indexOf(fillClass);
  return i === -1 ? 0 : i;
}

function clamp(value: number, min: number, max: number): number {
  return Math.max(min, Math.min(max, value));
}

function inView(p: { x: number; y: number }, x_min: number, x_max: number, y_min: number, y_max: number): boolean {
  return p.x >= x_min && p.x <= x_max && p.y >= y_min && p.y <= y_max;
}

function niceStep(range: number, targetTicks = 8): number {
  if (!Number.isFinite(range) || range <= 0) return 1;
  const rough = range / targetTicks;
  const magnitude = Math.pow(10, Math.floor(Math.log10(rough)));
  const residual = rough / magnitude;
  const step = residual < 1.5 ? 1 : residual < 3 ? 2 : residual < 7 ? 5 : 10;
  return step * magnitude;
}

function ticks(min: number, max: number, target = 8): number[] {
  const step = niceStep(max - min, target);
  const start = Math.ceil(min / step) * step;
  const result: number[] = [];
  for (let v = start; v <= max + 1e-9; v += step) result.push(Math.round(v / step) * step);
  return result;
}

// Angle axes: every 90° on a long range, 45° (or 30°) on shorter ones.
function degreeTicks(min: number, max: number): number[] {
  const range = max - min;
  const step = range >= 300 ? 90 : range > 200 ? 45 : range > 100 ? 30 : 15;
  const result: number[] = [];
  for (let v = Math.ceil(min / step) * step; v <= max + 1e-9; v += step) result.push(v);
  return result;
}

function fmt(value: number): string {
  const rounded = Math.round(value * 1000) / 1000;
  return Number.isInteger(rounded) ? String(rounded) : String(rounded);
}
