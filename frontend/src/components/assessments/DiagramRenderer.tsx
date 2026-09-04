import type { DiagramSpec } from "@/lib/assessmentsTypes";

// Schematic SVG diagrams built from the structured DiagramSpec data every
// question stores (never a flat image) — same principle as Newton-Notes'
// QuadraticGraphSpec/AreaModelGridSpec. Vertex positions are fixed,
// illustrative layouts, not computed to scale: real Edexcel exam diagrams
// for these question types are explicitly captioned "not drawn
// accurately", so a schematic triangle carrying the correct labels/values
// is the authentic convention, not a shortcut.

const STROKE = "#0f766e"; // assess-teal
const LABEL = "#0b2b26"; // assess-ink
const MUTED = "#64748b";

function sub(a: number[], b: number[]): number[] {
  return [a[0] - b[0], a[1] - b[1]];
}
function norm(v: number[]): number[] {
  const len = Math.hypot(v[0], v[1]) || 1;
  return [v[0] / len, v[1] / len];
}
function add(a: number[], b: number[]): number[] {
  return [a[0] + b[0], a[1] + b[1]];
}
function scale(v: number[], s: number): number[] {
  return [v[0] * s, v[1] * s];
}
function mid(a: number[], b: number[]): number[] {
  return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
}

function findIndex(labels: string[], letter: string): number {
  return labels.findIndex((l) => l.toUpperCase() === letter.toUpperCase());
}

function TriangleDiagram({ data }: { data: Record<string, unknown> }) {
  const labels = (data.labels as string[] | undefined)?.slice(0, 3) ?? ["A", "B", "C"];
  const V: number[][] = [
    [150, 28],
    [38, 192],
    [262, 192],
  ];
  const centroid = [
    (V[0][0] + V[1][0] + V[2][0]) / 3,
    (V[0][1] + V[1][1] + V[2][1]) / 3,
  ];

  const sideEntries: [string, number][] = Object.entries((data.sides as Record<string, number>) ?? {});
  const angleSource = { ...(data.angle_deg as Record<string, number> | undefined), ...(data.included_angle_deg as Record<string, number> | undefined) };
  const angleEntries: [string, number][] = Object.entries(angleSource ?? {});

  const sideLabels = sideEntries
    .map(([key, value]) => {
      let i = -1;
      let j = -1;
      if (key.length === 1) {
        const opp = findIndex(labels, key);
        if (opp === -1) return null;
        [i, j] = [0, 1, 2].filter((k) => k !== opp) as [number, number];
      } else {
        i = findIndex(labels, key[0]);
        j = findIndex(labels, key[key.length - 1]);
      }
      if (i === -1 || j === -1) return null;
      const point = mid(V[i], V[j]);
      const outward = norm(sub(point, centroid));
      const pos = add(point, scale(outward, 16));
      return { key, value, pos };
    })
    .filter((x): x is { key: string; value: number; pos: number[] } => x !== null);

  const angleLabels = angleEntries
    .map(([key, value]) => {
      const letter = key.length >= 3 ? key[1] : key[key.length - 1];
      const idx = findIndex(labels, letter);
      if (idx === -1) return null;
      const inward = norm(sub(centroid, V[idx]));
      const pos = add(V[idx], scale(inward, 30));
      return { key, value, pos };
    })
    .filter((x): x is { key: string; value: number; pos: number[] } => x !== null);

  return (
    <svg viewBox="0 0 300 220" className="h-40 w-full max-w-xs">
      <polygon points={V.map((p) => p.join(",")).join(" ")} fill="none" stroke={STROKE} strokeWidth={2} />
      {V.map((p, i) => {
        const outward = norm(sub(p, centroid));
        const labelPos = add(p, scale(outward, 14));
        return (
          <text key={i} x={labelPos[0]} y={labelPos[1]} fontSize={13} fontWeight={700} fill={LABEL} textAnchor="middle" dominantBaseline="middle">
            {labels[i]}
          </text>
        );
      })}
      {sideLabels.map(({ key, value, pos }) => (
        <text key={`s-${key}`} x={pos[0]} y={pos[1]} fontSize={11} fill={MUTED} textAnchor="middle" dominantBaseline="middle">
          {key}={value}
        </text>
      ))}
      {angleLabels.map(({ key, value, pos }) => (
        <text key={`a-${key}`} x={pos[0]} y={pos[1]} fontSize={11} fill={STROKE} fontWeight={600} textAnchor="middle" dominantBaseline="middle">
          {value}°
        </text>
      ))}
    </svg>
  );
}

function BearingsDiagram({ data }: { data: Record<string, unknown> }) {
  const legs = (data.legs as Record<string, number>) ?? {};
  const labels = (data.labels as string[] | undefined) ?? ["A", "B", "C"];
  const A = [55, 195];
  const B = [175, 85];
  const C = [285, 165];

  return (
    <svg viewBox="0 0 320 220" className="h-40 w-full max-w-xs">
      <line x1={A[0]} y1={A[1]} x2={B[0]} y2={B[1]} stroke={STROKE} strokeWidth={2} />
      <line x1={B[0]} y1={B[1]} x2={C[0]} y2={C[1]} stroke={STROKE} strokeWidth={2} />
      {/* North reference lines at A and B, per bearings convention */}
      <line x1={A[0]} y1={A[1]} x2={A[0]} y2={A[1] - 45} stroke={MUTED} strokeDasharray="3,3" strokeWidth={1} />
      <line x1={B[0]} y1={B[1]} x2={B[0]} y2={B[1] - 45} stroke={MUTED} strokeDasharray="3,3" strokeWidth={1} />
      <text x={A[0] + 4} y={A[1] - 40} fontSize={10} fill={MUTED}>N</text>
      <text x={B[0] + 4} y={B[1] - 40} fontSize={10} fill={MUTED}>N</text>
      <circle cx={A[0]} cy={A[1]} r={2.5} fill={LABEL} />
      <circle cx={B[0]} cy={B[1]} r={2.5} fill={LABEL} />
      <circle cx={C[0]} cy={C[1]} r={2.5} fill={LABEL} />
      <text x={A[0] - 14} y={A[1] + 8} fontSize={13} fontWeight={700} fill={LABEL}>{labels[0]}</text>
      <text x={B[0]} y={B[1] - 12} fontSize={13} fontWeight={700} fill={LABEL}>{labels[1]}</text>
      <text x={C[0] + 8} y={C[1] + 4} fontSize={13} fontWeight={700} fill={LABEL}>{labels[2]}</text>
      {Object.entries(legs).map(([key, value], i) => {
        const p = i === 0 ? mid(A, B) : mid(B, C);
        return (
          <text key={key} x={p[0] + 8} y={p[1]} fontSize={11} fill={MUTED}>
            {key}={value}km
          </text>
        );
      })}
      {typeof data.bearing_from_A_deg === "number" && (
        <text x={A[0] + 6} y={A[1] - 8} fontSize={10} fill={STROKE} fontWeight={600}>
          {String(data.bearing_from_A_deg).padStart(3, "0")}°
        </text>
      )}
      {typeof data.bearing_from_B_deg === "number" && (
        <text x={B[0] + 6} y={B[1] + 14} fontSize={10} fill={STROKE} fontWeight={600}>
          {String(data.bearing_from_B_deg).padStart(3, "0")}°
        </text>
      )}
    </svg>
  );
}

function CompositeTrianglesDiagram({ data }: { data: Record<string, unknown> }) {
  const t1 = (data.triangle_1 as Record<string, unknown>) ?? {};
  const t2 = (data.triangle_2 as Record<string, unknown>) ?? {};
  const labels1 = (t1.labels as string[] | undefined) ?? ["A", "B", "C"];
  const labels2 = (t2.labels as string[] | undefined) ?? ["B", "C", "D"];
  const B = [150, 35];
  const C = [150, 195];
  const A = [30, 115];
  const D = [270, 115];
  const side1 = Object.entries((t1.sides as Record<string, number>) ?? {})[0];
  const side2 = Object.entries((t2.sides as Record<string, number>) ?? {})[0];
  const angles1 = Object.entries((t1.angles_deg as Record<string, number>) ?? {});
  const angle2 = Object.entries((t2.angle_deg as Record<string, number>) ?? {})[0];

  return (
    <svg viewBox="0 0 300 220" className="h-40 w-full max-w-xs">
      <polygon points={`${A.join(",")} ${B.join(",")} ${C.join(",")}`} fill="none" stroke={STROKE} strokeWidth={2} />
      <polygon points={`${D.join(",")} ${B.join(",")} ${C.join(",")}`} fill="none" stroke={STROKE} strokeWidth={2} />
      <text x={B[0]} y={B[1] - 8} fontSize={13} fontWeight={700} fill={LABEL} textAnchor="middle">{labels1[1]}</text>
      <text x={C[0]} y={C[1] + 16} fontSize={13} fontWeight={700} fill={LABEL} textAnchor="middle">{labels1[2]}</text>
      <text x={A[0] - 6} y={A[1] + 4} fontSize={13} fontWeight={700} fill={LABEL} textAnchor="end">{labels1[0]}</text>
      <text x={D[0] + 6} y={D[1] + 4} fontSize={13} fontWeight={700} fill={LABEL}>{labels2[2]}</text>
      {side1 && (
        <text x={mid(A, B)[0] - 6} y={mid(A, B)[1] - 6} fontSize={11} fill={MUTED} textAnchor="middle">{side1[0]}={side1[1]}</text>
      )}
      {side2 && (
        <text x={mid(D, C)[0] + 6} y={mid(D, C)[1] + 10} fontSize={11} fill={MUTED} textAnchor="middle">{side2[0]}={side2[1]}</text>
      )}
      {angles1.map(([key, value], i) => (
        <text key={key} x={A[0] + 22} y={A[1] - 6 + i * 14} fontSize={10} fill={STROKE} fontWeight={600}>
          {key}={value}°
        </text>
      ))}
      {angle2 && (
        <text x={C[0] + 8} y={C[1] - 10} fontSize={10} fill={STROKE} fontWeight={600}>
          {angle2[0]}={angle2[1]}°
        </text>
      )}
    </svg>
  );
}

function ElevationDiagram({ data }: { data: Record<string, unknown> }) {
  const A = [30, 190];
  const B = [140, 190];
  const F = [250, 190];
  const T = [250, 40];
  const labels = (data.labels as string[] | undefined) ?? ["A", "B", "F", "T"];

  return (
    <svg viewBox="0 0 300 220" className="h-40 w-full max-w-xs">
      <line x1={10} y1={190} x2={280} y2={190} stroke={MUTED} strokeWidth={1} />
      <line x1={F[0]} y1={F[1]} x2={T[0]} y2={T[1]} stroke={STROKE} strokeWidth={2} />
      <line x1={A[0]} y1={A[1]} x2={T[0]} y2={T[1]} stroke={MUTED} strokeDasharray="3,3" strokeWidth={1} />
      <line x1={B[0]} y1={B[1]} x2={T[0]} y2={T[1]} stroke={MUTED} strokeDasharray="3,3" strokeWidth={1} />
      <circle cx={A[0]} cy={A[1]} r={2.5} fill={LABEL} />
      <circle cx={B[0]} cy={B[1]} r={2.5} fill={LABEL} />
      <circle cx={T[0]} cy={T[1]} r={2.5} fill={LABEL} />
      <text x={A[0]} y={A[1] + 16} fontSize={12} fontWeight={700} fill={LABEL} textAnchor="middle">{(labels[0] ?? "A")[0]}</text>
      <text x={B[0]} y={B[1] + 16} fontSize={12} fontWeight={700} fill={LABEL} textAnchor="middle">{(labels[1] ?? "B")[0]}</text>
      <text x={F[0]} y={F[1] + 16} fontSize={10} fill={MUTED} textAnchor="middle">foot</text>
      <text x={T[0] + 8} y={T[1]} fontSize={12} fontWeight={700} fill={LABEL}>{(labels[3] ?? "T")[0]}</text>
      {typeof data.elevation_at_A_deg === "number" && (
        <text x={A[0] + 6} y={A[1] - 10} fontSize={10} fill={STROKE} fontWeight={600}>{data.elevation_at_A_deg}°</text>
      )}
      {typeof data.elevation_at_B_deg === "number" && (
        <text x={B[0] + 6} y={B[1] - 10} fontSize={10} fill={STROKE} fontWeight={600}>{data.elevation_at_B_deg}°</text>
      )}
      {typeof data.AB === "number" && (
        <text x={mid(A, B)[0]} y={A[1] + 30} fontSize={10} fill={MUTED} textAnchor="middle">AB={data.AB}m</text>
      )}
    </svg>
  );
}

export default function DiagramRenderer({ diagram }: { diagram: DiagramSpec }) {
  const body = (() => {
    switch (diagram.kind) {
      case "triangle":
        return <TriangleDiagram data={diagram.data} />;
      case "bearings_triangle":
        return <BearingsDiagram data={diagram.data} />;
      case "composite_triangles":
        return <CompositeTrianglesDiagram data={diagram.data} />;
      case "elevation_problem":
        return <ElevationDiagram data={diagram.data} />;
      default:
        return null;
    }
  })();

  if (!body) {
    return diagram.caption ? (
      <p className="mt-2 rounded-lg bg-assess-paper px-3 py-2 text-xs text-slate-600">Diagram: {diagram.caption}</p>
    ) : null;
  }

  return (
    <div className="mt-3 rounded-lg border border-assess-teal/15 bg-assess-paper p-3">
      {body}
      <p className="mt-1 text-center text-[10px] uppercase tracking-wide text-slate-400">Not drawn accurately{diagram.caption ? ` — ${diagram.caption}` : ""}</p>
    </div>
  );
}
