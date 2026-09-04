import MathRenderer from "@/components/MathRenderer";
import type { AreaModelGridSpec } from "@/lib/notesTypes";

// Renders an exact grid/box-method multiplication diagram from structured
// data (see AreaModelGridSpec) rather than describing it in prose — every
// cell is literally the product of its row and column header, computed and
// independently re-checked (see verify_area_model_grid), the same principle
// QuadraticGraph already applies to plotted curves.
export default function AreaModelGrid({ spec }: { spec: AreaModelGridSpec }) {
  const { top_terms, side_terms, cells, result } = spec;
  const cornerCols = `72px repeat(${top_terms.length}, minmax(64px, 1fr))`;

  return (
    <div className="flex flex-col items-center gap-3">
      <div
        className="grid overflow-hidden rounded-lg border-2 border-notes-ink/70"
        style={{ gridTemplateColumns: cornerCols }}
        role="img"
        aria-label={`Area model grid multiplying ${side_terms.join(" + ")} by ${top_terms.join(" + ")}, giving ${result}`}
      >
        {/* corner */}
        <div className="flex items-center justify-center border-b-2 border-r-2 border-notes-ink/70 bg-notes-paper p-2 text-notes-ink/40">
          ×
        </div>
        {/* top headers */}
        {top_terms.map((term, j) => (
          <div
            key={`top-${j}`}
            className="flex items-center justify-center border-b-2 border-r-2 border-notes-ink/70 bg-notes-blue/10 p-2 text-base font-bold text-notes-blue last:border-r-0"
          >
            <MathRenderer text={`$${term}$`} />
          </div>
        ))}

        {side_terms.map((sideTerm, i) => (
          <div key={`row-${i}`} className="contents">
            {/* side header */}
            <div className="flex items-center justify-center border-r-2 border-notes-ink/70 bg-notes-pink/10 p-2 text-base font-bold text-notes-magenta">
              <MathRenderer text={`$${sideTerm}$`} />
            </div>
            {/* cells */}
            {top_terms.map((_, j) => (
              <div
                key={`cell-${i}-${j}`}
                className={`flex items-center justify-center border-r-2 border-notes-ink/70 bg-white p-3 text-lg last:border-r-0 ${
                  i < side_terms.length - 1 ? "border-b-2" : ""
                }`}
              >
                <MathRenderer text={`$${cells[i][j]}$`} />
              </div>
            ))}
          </div>
        ))}
      </div>

      <p className="text-center text-sm text-notes-ink/80">
        <MathRenderer
          text={`Add every cell: $${cells.flat().join("+")} = ${result}$`}
        />
      </p>
    </div>
  );
}
