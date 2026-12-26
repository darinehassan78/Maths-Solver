import MathRenderer from "@/components/MathRenderer";
import FunctionGraph from "@/components/FunctionGraph";
import type { NoteDiagram } from "@/lib/notesTypes";
import { BarChart, BarModel, DotPlot, Geometry, Scatter, Tree, Venn } from "./NoteFigures";

// Renders one accurate "Picture it" diagram. Every number drawn here was
// computed by the backend (app/services/note_diagrams.py) — this component
// only maps those values onto evenly scaled, labelled axes, so positions
// and lengths are true to scale (equal steps on an axis = equal values).
export default function NoteDiagramView({ diagram }: { diagram: NoteDiagram }) {
  return (
    // A grid of small graphs may break between its rows when printed (each
    // panel stays whole); every other diagram is kept on one page.
    <figure className={`${diagram.kind === "function_grid" ? "breakable-figure" : "avoid-break"} rounded-lg bg-white p-3 shadow-sm`}>
      {diagram.title && (
        <figcaption className="notes-heading mb-2 text-base text-notes-ink">
          <MathRenderer text={diagram.title} />
        </figcaption>
      )}
      {diagram.kind === "function_graph" && diagram.graph && (
        <FunctionGraph
          spec={diagram.graph}
          extras={graphExtras(diagram)}
        />
      )}
      {diagram.kind === "function_grid" && (
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
          {diagram.panels.map((panel, i) => (
            <div key={i} className="avoid-break rounded-md border border-slate-100 p-1.5">
              {panel.title && (
                <p className="notes-heading px-1 text-sm text-notes-ink">
                  <MathRenderer text={panel.title} />
                </p>
              )}
              {panel.graph && <FunctionGraph compact spec={panel.graph} extras={graphExtras(panel)} />}
            </div>
          ))}
        </div>
      )}
      {diagram.kind === "number_line" && <NumberLine d={diagram} />}
      {diagram.kind === "histogram" && <Histogram d={diagram} />}
      {diagram.kind === "box_plot" && <BoxPlot d={diagram} />}
      {diagram.kind === "stem_and_leaf" && <StemAndLeaf d={diagram} />}
      {diagram.kind === "flowchart" && <Flowchart d={diagram} />}
      {(diagram.kind === "geometry" || diagram.kind === "triangle") && diagram.geo && <Geometry d={diagram} />}
      {diagram.kind === "venn" && <Venn d={diagram} />}
      {diagram.kind === "tree" && <Tree d={diagram} />}
      {diagram.kind === "scatter" && <Scatter d={diagram} />}
      {diagram.kind === "bar_chart" && <BarChart d={diagram} />}
      {diagram.kind === "dot_plot" && <DotPlot d={diagram} />}
      {diagram.kind === "bar_model" && <BarModel d={diagram} />}
      {diagram.caption && (
        <p className="mt-2 text-xs leading-relaxed text-slate-600">
          <MathRenderer text={diagram.caption} />
        </p>
      )}
    </figure>
  );
}

// ------------------------------------------------------------ helpers

function graphExtras(d: NoteDiagram) {
  return {
    shades: d.shade_polygons,
    dashed: d.functions.flatMap((f, i) => (f.dashed ? [i] : [])),
    points: [...d.marked_points, ...d.intersections],
    lines: d.overlay_lines ?? [],
  };
}

const W = 640;
const PADX = 36;
const CHAR = 6.6; // approx glyph width at fontSize 11.5, for label spacing
const INTERVAL_COLORS = ["#1e6bff", "#d6006f", "#7ed957", "#ff7a29"];

function niceStep(range: number, target = 10): number {
  if (!Number.isFinite(range) || range <= 0) return 1;
  const rough = range / target;
  const mag = Math.pow(10, Math.floor(Math.log10(rough)));
  const r = rough / mag;
  return (r < 1.5 ? 1 : r < 3 ? 2 : r < 7 ? 5 : 10) * mag;
}

function ticks(min: number, max: number, target = 10): number[] {
  const step = niceStep(max - min, target);
  const out: number[] = [];
  for (let v = Math.ceil(min / step - 1e-9) * step; v <= max + 1e-9; v += step) out.push(Math.round(v / step) * step);
  return out;
}

function fmt(v: number): string {
  const r = Math.round(v * 1000) / 1000;
  return String(r);
}

// Puts labels on the fewest rows so none overlap (greedy, left to right).
function assignRows(items: { x: number; text: string }[]): number[] {
  const rowEnds: number[] = [];
  const order = items.map((it, i) => ({ ...it, i })).sort((a, b) => a.x - b.x);
  const rows = new Array(items.length).fill(0);
  for (const it of order) {
    const half = (it.text.length * CHAR) / 2 + 4;
    let row = rowEnds.findIndex((end) => end < it.x - half);
    if (row === -1) {
      row = rowEnds.length;
      rowEnds.push(0);
    }
    rowEnds[row] = it.x + half;
    rows[it.i] = row;
  }
  return rows;
}

// -------------------------------------------------------- number line

function NumberLine({ d }: { d: NoteDiagram }) {
  const min = d.line_min ?? 0;
  const max = d.line_max ?? 10;
  const toX = (v: number) => PADX + ((v - min) / (max - min)) * (W - 2 * PADX);
  const tks = ticks(min, max, 12);
  const pointRows = assignRows(d.number_line_points.map((p) => ({ x: toX(p.value), text: p.label })));
  const nLabelRows = Math.max(0, ...pointRows.map((r) => r + 1));
  const nIntervals = d.number_line_intervals.length;
  const top = 18 + nLabelRows * 16;
  const lineY = top + 14 + nIntervals * 14;
  // Interval labels go below the tick numbers (away from the point labels
  // and their dotted guides above the line), in rows so none overlap.
  const ivCentre = (iv: (typeof d.number_line_intervals)[number]) =>
    ((iv.start === null ? PADX - 14 : toX(iv.start)) + (iv.end === null ? W - PADX + 14 : toX(iv.end))) / 2;
  const ivRows = assignRows(d.number_line_intervals.map((iv) => ({ x: ivCentre(iv), text: iv.label })));
  const nIvRows = d.number_line_intervals.some((iv) => iv.label) ? Math.max(0, ...ivRows.map((r) => r + 1)) : 0;
  const H = lineY + 40 + nIvRows * 16;

  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-auto w-full" role="img" aria-label={d.title || "Number line"}>
      <defs>
        <marker id="nl-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0,0 L10,5 L0,10 z" fill="#1b1530" />
        </marker>
      </defs>
      <line x1={PADX - 18} y1={lineY} x2={W - PADX + 18} y2={lineY} stroke="#1b1530" strokeWidth={2} markerStart="url(#nl-arrow)" markerEnd="url(#nl-arrow)" />
      {tks.map((t) => (
        <g key={t}>
          <line x1={toX(t)} y1={lineY - 6} x2={toX(t)} y2={lineY + 6} stroke="#1b1530" strokeWidth={1.5} />
          <text x={toX(t)} y={lineY + 22} fontSize={11.5} textAnchor="middle" fill="#475569">
            {fmt(t)}
          </text>
        </g>
      ))}

      {d.number_line_intervals.map((iv, i) => {
        const y = lineY - 12 - i * 14;
        const color = INTERVAL_COLORS[i % INTERVAL_COLORS.length];
        const x1 = iv.start === null ? PADX - 14 : toX(iv.start);
        const x2 = iv.end === null ? W - PADX + 14 : toX(iv.end);
        return (
          <g key={`iv${i}`}>
            <line x1={x1} y1={y} x2={x2} y2={y} stroke={color} strokeWidth={4} strokeLinecap="round" />
            {iv.start !== null && (
              <circle cx={x1} cy={y} r={5.5} fill={iv.include_start ? color : "white"} stroke={color} strokeWidth={2} />
            )}
            {iv.end !== null && <circle cx={x2} cy={y} r={5.5} fill={iv.include_end ? color : "white"} stroke={color} strokeWidth={2} />}
            {iv.label && (
              <text x={(x1 + x2) / 2} y={lineY + 40 + ivRows[i] * 16} fontSize={11.5} textAnchor="middle" fill={color} fontWeight={700}>
                {iv.label}
              </text>
            )}
          </g>
        );
      })}

      {d.number_line_points.map((p, i) => {
        const x = toX(p.value);
        const labelY = top - pointRows[i] * 16;
        return (
          <g key={`pt${i}`}>
            <line x1={x} y1={labelY + 4} x2={x} y2={lineY - 7} stroke="#d6006f" strokeWidth={1} strokeDasharray="3 3" />
            <circle cx={x} cy={lineY} r={6} fill={p.open ? "white" : "#d6006f"} stroke="#d6006f" strokeWidth={2} />
            <text x={x} y={labelY} fontSize={12} textAnchor="middle" fill="#1b1530" fontWeight={600}>
              {p.label}
            </text>
          </g>
        );
      })}
    </svg>
  );
}

// ---------------------------------------------------------- histogram

function Histogram({ d }: { d: NoteDiagram }) {
  const H = 340;
  const L = 58;
  const R = 20;
  const T = 18;
  const B = 48;
  const xMin = Math.min(...d.bars.map((b) => b.lower));
  const xMax = Math.max(...d.bars.map((b) => b.upper));
  const yMax = Math.max(...d.bars.map((b) => b.frequency_density)) * 1.15;
  const toX = (v: number) => L + ((v - xMin) / (xMax - xMin)) * (W - L - R);
  const toY = (v: number) => H - B - (v / yMax) * (H - T - B);
  const yt = ticks(0, yMax, 6);
  const xt = Array.from(new Set(d.bars.flatMap((b) => [b.lower, b.upper]))).sort((a, b) => a - b);
  // narrow classes put boundaries close together: a label that would touch
  // the one before it drops to a second row
  const rowEnd = [-Infinity, -Infinity];
  const xtRow = xt.map((t) => {
    const half = (fmt(t).length * 6.2 + 4) / 2;
    const row = toX(t) - half > rowEnd[0] ? 0 : 1;
    rowEnd[row] = toX(t) + half;
    return row;
  });

  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-auto w-full" role="img" aria-label={d.title || "Histogram"}>
      {yt.map((t) => (
        <g key={`y${t}`}>
          <line x1={L} y1={toY(t)} x2={W - R} y2={toY(t)} stroke="#1e6bff" strokeOpacity={0.1} />
          <text x={L - 6} y={toY(t) + 4} fontSize={11} textAnchor="end" fill="#475569">
            {fmt(t)}
          </text>
        </g>
      ))}
      {d.bars.map((b, i) => {
        const x1 = toX(b.lower);
        const x2 = toX(b.upper);
        const y = toY(b.frequency_density);
        return (
          <g key={`b${i}`}>
            <rect x={x1} y={y} width={x2 - x1} height={H - B - y} fill={i % 2 ? "#ffd23f" : "#ff3d9a"} fillOpacity={0.55} stroke="#1b1530" strokeWidth={1.5} />
            {x2 - x1 > 34 && (
              // inside the bar when it's tall enough, otherwise just above it
              <text x={(x1 + x2) / 2} y={H - B - y >= 22 ? y + 15 : y - 5} fontSize={10.5} textAnchor="middle" fill="#1b1530">
                f = {fmt(b.frequency)}
              </text>
            )}
          </g>
        );
      })}
      <line x1={L} y1={H - B} x2={W - R} y2={H - B} stroke="#1b1530" strokeWidth={1.75} />
      <line x1={L} y1={T} x2={L} y2={H - B} stroke="#1b1530" strokeWidth={1.75} />
      {xt.map((t, i) => (
        <g key={`x${t}`}>
          <text x={toX(t)} y={H - B + 16 + xtRow[i] * 13} fontSize={11} textAnchor="middle" fill="#475569">
            {fmt(t)}
          </text>
        </g>
      ))}
      <text x={(L + W - R) / 2} y={H - 8} fontSize={12} textAnchor="middle" fill="#1b1530" fontWeight={600}>
        {d.x_label}
      </text>
      <text x={14} y={(T + H - B) / 2} fontSize={12} textAnchor="middle" fill="#1b1530" fontWeight={600} transform={`rotate(-90 14 ${(T + H - B) / 2})`}>
        Frequency density
      </text>
    </svg>
  );
}

// ----------------------------------------------------------- box plot

function BoxPlot({ d }: { d: NoteDiagram }) {
  const all = d.boxes.flatMap((b) => [b.low_whisker, b.high_whisker, ...b.outliers]);
  const span = Math.max(...all) - Math.min(...all) || 1;
  const xMin = Math.min(...all) - span * 0.06;
  const xMax = Math.max(...all) + span * 0.06;
  const L = Math.min(200, 24 + Math.max(...d.boxes.map((b) => b.label.length)) * 7.2);
  const R = 20;
  const rowH = 64;
  const axisY = 30 + d.boxes.length * rowH;
  // room under the tick numbers for the axis title (descenders included)
  const H = axisY + 30 + (d.x_label ? 18 : 0);
  const toX = (v: number) => L + ((v - xMin) / (xMax - xMin)) * (W - L - R);
  const xt = ticks(xMin, xMax, 10);

  return (
    <div>
      <svg viewBox={`0 0 ${W} ${H}`} className="h-auto w-full" role="img" aria-label={d.title || "Box plot"}>
        {xt.map((t) => (
          <g key={`t${t}`}>
            <line x1={toX(t)} y1={16} x2={toX(t)} y2={axisY} stroke="#1e6bff" strokeOpacity={0.1} />
            <line x1={toX(t)} y1={axisY} x2={toX(t)} y2={axisY + 5} stroke="#1b1530" />
            <text x={toX(t)} y={axisY + 18} fontSize={11} textAnchor="middle" fill="#475569">
              {fmt(t)}
            </text>
          </g>
        ))}
        <line x1={L} y1={axisY} x2={W - R} y2={axisY} stroke="#1b1530" strokeWidth={1.75} />
        {d.boxes.map((b, i) => {
          const cy = 30 + i * rowH + rowH / 2 - 8;
          const color = INTERVAL_COLORS[i % INTERVAL_COLORS.length];
          return (
            <g key={b.label}>
              <text x={L - 10} y={cy + 4} fontSize={12} textAnchor="end" fill="#1b1530" fontWeight={600}>
                {b.label}
              </text>
              <line x1={toX(b.low_whisker)} y1={cy} x2={toX(b.q1)} y2={cy} stroke="#1b1530" strokeWidth={1.75} />
              <line x1={toX(b.q3)} y1={cy} x2={toX(b.high_whisker)} y2={cy} stroke="#1b1530" strokeWidth={1.75} />
              <line x1={toX(b.low_whisker)} y1={cy - 10} x2={toX(b.low_whisker)} y2={cy + 10} stroke="#1b1530" strokeWidth={1.75} />
              <line x1={toX(b.high_whisker)} y1={cy - 10} x2={toX(b.high_whisker)} y2={cy + 10} stroke="#1b1530" strokeWidth={1.75} />
              <rect x={toX(b.q1)} y={cy - 18} width={toX(b.q3) - toX(b.q1)} height={36} fill={color} fillOpacity={0.18} stroke={color} strokeWidth={2} />
              <line x1={toX(b.median)} y1={cy - 18} x2={toX(b.median)} y2={cy + 18} stroke={color} strokeWidth={3} />
              {b.outliers.map((o, j) => (
                <g key={j} stroke="#d6006f" strokeWidth={2}>
                  <line x1={toX(o) - 5} y1={cy - 5} x2={toX(o) + 5} y2={cy + 5} />
                  <line x1={toX(o) - 5} y1={cy + 5} x2={toX(o) + 5} y2={cy - 5} />
                </g>
              ))}
            </g>
          );
        })}
        {d.x_label && (
          <text x={(L + W - R) / 2} y={axisY + 38} fontSize={11.5} textAnchor="middle" fill="#1b1530" fontWeight={600}>
            {d.x_label}
          </text>
        )}
      </svg>
      <div className="mt-2 overflow-x-auto">
        <table className="w-full text-xs text-slate-700">
          <thead>
            <tr className="text-left text-slate-500">
              <th className="pr-2 font-semibold"></th>
              <th className="pr-2 font-semibold">Lowest</th>
              <th className="pr-2 font-semibold">Q₁</th>
              <th className="pr-2 font-semibold">Median</th>
              <th className="pr-2 font-semibold">Q₃</th>
              <th className="pr-2 font-semibold">Highest</th>
              <th className="font-semibold">Outliers</th>
            </tr>
          </thead>
          <tbody>
            {d.boxes.map((b) => (
              <tr key={b.label}>
                <td className="pr-2 font-semibold">{b.label}</td>
                <td className="pr-2">{fmt(b.low_whisker)}</td>
                <td className="pr-2">{fmt(b.q1)}</td>
                <td className="pr-2">{fmt(b.median)}</td>
                <td className="pr-2">{fmt(b.q3)}</td>
                <td className="pr-2">{fmt(b.high_whisker)}</td>
                <td>{b.outliers.length ? b.outliers.map(fmt).join(", ") : "none"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ------------------------------------------------------ stem and leaf

function StemAndLeaf({ d }: { d: NoteDiagram }) {
  return (
    <div className="overflow-x-auto">
      <table className="font-mono text-base text-notes-ink">
        <tbody>
          {d.stem_rows.map((row) => (
            <tr key={row.stem}>
              <td className="border-r-2 border-notes-ink pr-3 text-right font-bold">{row.stem}</td>
              <td className="pl-3 tracking-[0.35em]">{row.leaves.join("")}</td>
            </tr>
          ))}
        </tbody>
      </table>
      {d.key && <p className="mt-2 text-xs font-semibold text-slate-600">Key: {d.key}</p>}
    </div>
  );
}

// ---------------------------------------------------------- flowchart

function Flowchart({ d }: { d: NoteDiagram }) {
  return (
    <ol className="flex flex-col items-stretch gap-1">
      {d.steps.map((step, i) => (
        <li key={i} className="flex flex-col items-center">
          <div className="w-full rounded-lg border-2 border-notes-blue/40 bg-notes-blue/5 px-3 py-2 text-sm text-notes-ink">
            <span className="mr-2 font-bold text-notes-blue">{i + 1}</span>
            <MathRenderer text={step} />
          </div>
          {i < d.steps.length - 1 && <span className="text-lg leading-none text-notes-blue">↓</span>}
        </li>
      ))}
      {d.cyclic && <li className="text-center text-xs font-semibold text-notes-magenta">↺ then back to step 1 and repeat</li>}
    </ol>
  );
}
