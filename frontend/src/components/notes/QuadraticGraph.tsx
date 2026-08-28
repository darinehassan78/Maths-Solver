import type { QuadraticGraphSpec } from "@/lib/notesTypes";

const WIDTH = 640;
const HEIGHT = 440;
const PAD = 34;
const PLOT_W = WIDTH - PAD * 2;
const PLOT_H = HEIGHT - PAD * 2;

// Renders an exact plot of y = ax^2 + bx + c from structured data (see
// QuadraticGraphSpec) rather than a decorative sketch — every curve point,
// grid line, and marked point is computed from a/b/c, so the graph can
// never silently disagree with the worked example's algebra. Reusable for
// any future topic that centres on a single quadratic.
export default function QuadraticGraph({ spec }: { spec: QuadraticGraphSpec }) {
  const { a, b, c, x_min, x_max, y_min, y_max, vertex, roots, y_intercept, axis_of_symmetry_x } = spec;

  const toPx = (x: number) => PAD + ((x - x_min) / (x_max - x_min)) * PLOT_W;
  const toPy = (y: number) => PAD + PLOT_H - ((y - y_min) / (y_max - y_min)) * PLOT_H;
  const f = (x: number) => a * x * x + b * x + c;

  const samplePath = (fromX: number, toX: number, steps = 48) =>
    Array.from({ length: steps + 1 }, (_, i) => {
      const x = fromX + ((toX - fromX) * i) / steps;
      return `${i === 0 ? "M" : "L"} ${toPx(x).toFixed(2)} ${toPy(f(x)).toFixed(2)}`;
    }).join(" ");

  const leftPath = samplePath(x_min, axis_of_symmetry_x);
  const rightPath = samplePath(axis_of_symmetry_x, x_max);

  const xTicks: number[] = [];
  for (let x = Math.ceil(x_min); x <= Math.floor(x_max); x++) xTicks.push(x);
  const yTicks: number[] = [];
  for (let y = Math.ceil(y_min); y <= Math.floor(y_max); y++) yTicks.push(y);

  const xAxisY = 0 >= y_min && 0 <= y_max ? toPy(0) : null;
  const yAxisX = 0 >= x_min && 0 <= x_max ? toPx(0) : null;

  return (
    <svg
      viewBox={`0 0 ${WIDTH} ${HEIGHT}`}
      className="h-auto w-full"
      role="img"
      aria-label={`Graph of y = ${a}x^2 + ${b}x + ${c}, showing the vertex, roots, and y-intercept`}
    >
      {/* grid */}
      {xTicks.map((x) => (
        <line key={`gx${x}`} x1={toPx(x)} y1={PAD} x2={toPx(x)} y2={PAD + PLOT_H} stroke="#1e6bff" strokeOpacity={0.13} strokeWidth={1} />
      ))}
      {yTicks.map((y) => (
        <line key={`gy${y}`} x1={PAD} y1={toPy(y)} x2={PAD + PLOT_W} y2={toPy(y)} stroke="#1e6bff" strokeOpacity={0.13} strokeWidth={1} />
      ))}

      {/* axes */}
      {xAxisY !== null && <line x1={PAD} y1={xAxisY} x2={PAD + PLOT_W} y2={xAxisY} stroke="#1b1530" strokeWidth={1.75} />}
      {yAxisX !== null && <line x1={yAxisX} y1={PAD} x2={yAxisX} y2={PAD + PLOT_H} stroke="#1b1530" strokeWidth={1.75} />}
      {xAxisY !== null &&
        xTicks
          // Roots and the axis-of-symmetry already get their own labels
          // right at these x-values — an integer tick label here would
          // sit on top of them.
          .filter((x) => x !== 0 && x !== axis_of_symmetry_x && !roots.some((r) => r.x === x))
          .map((x) => (
            <text key={`xt${x}`} x={toPx(x)} y={xAxisY + 16} fontSize={12} fill="#1b1530" textAnchor="middle">
              {x}
            </text>
          ))}
      {yAxisX !== null &&
        yTicks
          .filter((y) => y !== 0)
          .map((y) => (
            <text key={`yt${y}`} x={yAxisX - 8} y={toPy(y) + 4} fontSize={12} fill="#1b1530" textAnchor="end">
              {y}
            </text>
          ))}

      {/* axis of symmetry */}
      <line
        x1={toPx(axis_of_symmetry_x)}
        y1={PAD}
        x2={toPx(axis_of_symmetry_x)}
        y2={PAD + PLOT_H}
        stroke="#8b5cf6"
        strokeWidth={2}
        strokeDasharray="7 6"
      />
      <text x={toPx(axis_of_symmetry_x)} y={PAD - 10} fontSize={12} fontWeight={700} fill="#8b5cf6" textAnchor="middle">
        x = {axis_of_symmetry_x}
      </text>

      {/* the two mirror-image halves, in different colours */}
      <path d={leftPath} fill="none" stroke="#ff3d9a" strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" />
      <path d={rightPath} fill="none" stroke="#1e6bff" strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" />

      {/* y-intercept */}
      {y_intercept && (
        <g>
          <circle cx={toPx(y_intercept.x)} cy={toPy(y_intercept.y)} r={5} fill="#1b1530" />
          <text x={toPx(y_intercept.x) + 10} y={toPy(y_intercept.y) - 8} fontSize={13} fontWeight={600} fill="#1b1530">
            {y_intercept.label}
          </text>
        </g>
      )}

      {/* roots */}
      {roots.map((root) => (
        <g key={root.label}>
          <circle cx={toPx(root.x)} cy={toPy(root.y)} r={5} fill="#1b1530" />
          <text x={toPx(root.x)} y={toPy(root.y) + 22} fontSize={13} fontWeight={600} fill="#1b1530" textAnchor="middle">
            {root.label}
          </text>
        </g>
      ))}

      {/* vertex, called out with an arrow */}
      <path
        d={`M ${toPx(vertex.x) + 46} ${toPy(vertex.y) + 34} Q ${toPx(vertex.x) + 20} ${toPy(vertex.y) + 30} ${toPx(vertex.x) + 6} ${toPy(vertex.y) + 8}`}
        fill="none"
        stroke="#1b1530"
        strokeWidth={1.75}
        markerEnd="url(#arrowhead)"
      />
      <circle cx={toPx(vertex.x)} cy={toPy(vertex.y)} r={7} fill="#ffd23f" stroke="#1b1530" strokeWidth={2} />
      <text x={toPx(vertex.x) + 50} y={toPy(vertex.y) + 40} fontSize={14} fontWeight={700} fill="#1b1530">
        {vertex.label}
      </text>

      <defs>
        <marker id="arrowhead" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
          <path d="M0,0 L8,4 L0,8 Z" fill="#1b1530" />
        </marker>
      </defs>
    </svg>
  );
}
