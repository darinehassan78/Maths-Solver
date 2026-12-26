import type { ReactNode } from "react";
import MathRenderer from "@/components/MathRenderer";
import type { BinomialDiagramSpec } from "@/lib/notesTypes";

// Three-panel picture for the Binomial Theorem, drawn from structured data
// (see BinomialDiagramSpec, which checks every number on the backend) rather
// than asking the student to imagine it: (1) Pascal's triangle with one
// "add the two above" step marked, (2) row n lined up against the terms of
// (a+b)^n, (3) every way of choosing b from r brackets.

const INK = "#1b1530";
const PINK = "#ff3d9a";
const ORANGE = "#ff7a29";
const BLUE = "#1e6bff";

const COL_GAP = 64;
const ROW_GAP = 76;
const RADIUS = 21;
const TOP = 34;

function Step({ number, title, children }: { number: number; title: string; children: ReactNode }) {
  return (
    <div className="rounded-xl border-2 border-notes-ink/10 bg-white p-4">
      <div className="mb-3 flex items-center gap-2">
        <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-notes-ink text-sm font-bold text-white">
          {number}
        </span>
        <h3 className="text-base font-bold text-notes-ink">{title}</h3>
      </div>
      {children}
    </div>
  );
}

function PascalTriangle({ spec }: { spec: BinomialDiagramSpec }) {
  const { n, pascal_rows, addition_example } = spec;
  const [addRow, addPos] = addition_example;
  // Only a narrow strip for the "row i" labels, so the triangle fills the width on phones.
  const labelStrip = 54;
  const width = labelStrip + n * COL_GAP + 2 * RADIUS + 12;
  const centre = labelStrip + RADIUS + 6 + (n / 2) * COL_GAP;
  const height = TOP + n * ROW_GAP + RADIUS + 14;
  const cx = (row: number, pos: number) => centre + (pos - row / 2) * COL_GAP;
  const cy = (row: number) => TOP + row * ROW_GAP;

  const isParent = (row: number, pos: number) =>
    row === addRow - 1 && (pos === addPos - 1 || pos === addPos);
  const isChild = (row: number, pos: number) => row === addRow && pos === addPos;

  // Arrow from each parent's edge to the child's edge, so heads aren't hidden under circles.
  const arrow = (fromPos: number) => {
    const x1 = cx(addRow - 1, fromPos);
    const y1 = cy(addRow - 1);
    const x2 = cx(addRow, addPos);
    const y2 = cy(addRow);
    const len = Math.hypot(x2 - x1, y2 - y1);
    const ux = (x2 - x1) / len;
    const uy = (y2 - y1) / len;
    return {
      x1: x1 + ux * (RADIUS + 2),
      y1: y1 + uy * (RADIUS + 2),
      x2: x2 - ux * (RADIUS + 6),
      y2: y2 - uy * (RADIUS + 6),
    };
  };

  const parentA = pascal_rows[addRow - 1][addPos - 1];
  const parentB = pascal_rows[addRow - 1][addPos];

  return (
    <>
      <svg
        viewBox={`0 0 ${width} ${height}`}
        className="mx-auto h-auto w-full max-w-sm"
        role="img"
        aria-label={`Pascal's triangle rows 0 to ${n}. Row ${n} is ${pascal_rows[n].join(", ")}. Example: ${parentA} plus ${parentB} makes ${pascal_rows[addRow][addPos]}.`}
      >
        <defs>
          <marker id="pascal-arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill={ORANGE} />
          </marker>
        </defs>

        {pascal_rows.map((row, i) => (
          <text
            key={`label-${i}`}
            x={4}
            y={cy(i) + 5}
            fontSize={14}
            fontWeight={i === n ? 700 : 400}
            fill={i === n ? PINK : INK}
            fillOpacity={i === n ? 1 : 0.55}
          >
            row {i}
          </text>
        ))}

        {[addPos - 1, addPos].map((p) => {
          const a = arrow(p);
          return (
            <line key={`arrow-${p}`} {...a} stroke={ORANGE} strokeWidth={3} markerEnd="url(#pascal-arrow)" />
          );
        })}

        {pascal_rows.map((row, i) =>
          row.map((value, k) => {
            const highlightRow = i === n;
            const parent = isParent(i, k);
            const child = isChild(i, k);
            const fill = parent ? ORANGE : highlightRow ? PINK : "#ffffff";
            const textFill = parent || highlightRow ? "#ffffff" : INK;
            return (
              <g key={`n-${i}-${k}`}>
                {child && <circle cx={cx(i, k)} cy={cy(i)} r={RADIUS + 5} fill="none" stroke={ORANGE} strokeWidth={3} />}
                <circle
                  cx={cx(i, k)}
                  cy={cy(i)}
                  r={RADIUS}
                  fill={fill}
                  stroke={parent ? ORANGE : highlightRow ? PINK : INK}
                  strokeOpacity={parent || highlightRow ? 1 : 0.35}
                  strokeWidth={2}
                />
                <text x={cx(i, k)} y={cy(i) + 6} fontSize={18} fontWeight={700} fill={textFill} textAnchor="middle">
                  {value}
                </text>
              </g>
            );
          }),
        )}

        <text x={cx(addRow - 1, addPos - 0.5)} y={cy(addRow - 1) + 6} fontSize={18} fontWeight={800} fill={ORANGE} textAnchor="middle">
          +
        </text>
      </svg>
      <ul className="mt-3 space-y-1 text-sm text-notes-ink">
        <li>
          Every row starts and ends with <strong>1</strong>.
        </li>
        <li>
          Every other number is <span className="font-bold text-notes-orange">the two numbers above it added together</span>:{" "}
          <span className="font-bold text-notes-orange">
            {parentA} + {parentB} = {pascal_rows[addRow][addPos]}
          </span>
          .
        </li>
        <li>
          <span className="font-bold text-notes-pink">Row {n}</span> gives the numbers in front of each term of{" "}
          <MathRenderer text={`$(a+b)^${n}$`} />.
        </li>
      </ul>
    </>
  );
}

function powerTex(letter: string, power: number) {
  if (power === 0) return `${letter}^0`;
  if (power === 1) return letter;
  return `${letter}^${power}`;
}

function termTex(coefficient: number, aPower: number, bPower: number) {
  const parts = [aPower > 0 ? powerTex("a", aPower) : "", bPower > 0 ? powerTex("b", bPower) : ""].join("");
  return coefficient === 1 ? parts || "1" : `${coefficient}${parts}`;
}

function TermTable({ spec }: { spec: BinomialDiagramSpec }) {
  const { n, pascal_rows } = spec;
  const coefficients = pascal_rows[n];
  const terms = coefficients.map((c, r) => termTex(c, n - r, r));
  const splitAt = Math.ceil(terms.length / 2);
  const columns = `auto repeat(${n + 1}, minmax(0, 1fr))`;
  const label = "flex items-center pr-2 text-[11px] font-semibold uppercase leading-tight tracking-wide text-notes-ink/60 sm:text-xs";
  const cell = "flex items-center justify-center py-1.5 text-base sm:text-lg";
  const header = "flex items-end justify-center pb-1 text-center text-[11px] font-semibold uppercase leading-tight tracking-wide text-notes-ink/60";

  return (
    <>
      {/* Phones: one row per term, so five terms never have to squeeze side by side. */}
      <div className="grid grid-cols-[auto_1fr_1fr_auto_1.4fr] gap-x-2 gap-y-1 sm:hidden">
        <div className={header}>Row {n}</div>
        <div className={header}>a ↓</div>
        <div className={header}>b ↑</div>
        <div className={header}>Add</div>
        <div className={header}>Term</div>
        {coefficients.map((c, r) => (
          <div key={`m-${r}`} className="contents">
            <div className={cell}>
              <span className="flex h-8 w-8 items-center justify-center rounded-full bg-notes-pink text-sm font-bold text-white">{c}</span>
            </div>
            <div className={`${cell} font-bold text-notes-blue ${n - r === 0 ? "opacity-30" : ""}`}>
              <MathRenderer text={`$${powerTex("a", n - r)}$`} />
            </div>
            <div className={`${cell} font-bold text-notes-magenta ${r === 0 ? "opacity-30" : ""}`}>
              <MathRenderer text={`$${powerTex("b", r)}$`} />
            </div>
            <div className={`${cell} text-xs text-notes-ink/70`}>
              <span className="rounded-full bg-notes-lime/30 px-1.5 py-0.5 font-semibold">
                {n - r}+{r}={n}
              </span>
            </div>
            <div className={`${cell} rounded-md bg-notes-yellow/40 font-semibold text-notes-ink`}>
              <MathRenderer text={`$${termTex(c, n - r, r)}$`} />
            </div>
          </div>
        ))}
      </div>

      <div className="hidden gap-x-1 gap-y-1 sm:grid" style={{ gridTemplateColumns: columns }}>
        <div className={label}>Row {n}</div>
        {coefficients.map((c, r) => (
          <div key={`c-${r}`} className={cell}>
            <span className="flex h-9 w-9 items-center justify-center rounded-full bg-notes-pink text-base font-bold text-white">{c}</span>
          </div>
        ))}

        <div className={label}>Power of a ↓</div>
        {coefficients.map((_, r) => (
          <div key={`a-${r}`} className={`${cell} font-bold text-notes-blue ${n - r === 0 ? "opacity-30" : ""}`}>
            <MathRenderer text={`$${powerTex("a", n - r)}$`} />
          </div>
        ))}

        <div className={label}>Power of b ↑</div>
        {coefficients.map((_, r) => (
          <div key={`b-${r}`} className={`${cell} font-bold text-notes-magenta ${r === 0 ? "opacity-30" : ""}`}>
            <MathRenderer text={`$${powerTex("b", r)}$`} />
          </div>
        ))}

        <div className={label}>Powers add to</div>
        {coefficients.map((_, r) => (
          <div key={`s-${r}`} className={`${cell} text-sm text-notes-ink/70`}>
            <span className="rounded-full bg-notes-lime/30 px-2 py-0.5 font-semibold">
              {n - r}+{r}={n}
            </span>
          </div>
        ))}

        <div className={label}>Term</div>
        {coefficients.map((c, r) => (
          <div key={`t-${r}`} className={`${cell} rounded-md bg-notes-yellow/40 font-semibold text-notes-ink`}>
            <MathRenderer text={`$${termTex(c, n - r, r)}$`} />
          </div>
        ))}
      </div>
      <div className="mt-4 rounded-lg bg-notes-paper px-3 py-2 text-center text-base text-notes-ink sm:text-lg">
        {/* Phones: split across two lines so the last terms aren't cut off. */}
        <div className="sm:hidden">
          <MathRenderer text={`$(a+b)^${n} = ${terms.slice(0, splitAt).join(" + ")}$`} />
          <br />
          <MathRenderer text={`$+\\ ${terms.slice(splitAt).join(" + ")}$`} />
        </div>
        <div className="hidden sm:block">
          <MathRenderer text={`$(a+b)^${n} = ${terms.join(" + ")}$`} />
        </div>
      </div>
      <p className="mt-2 text-sm text-notes-ink/80">
        Faded powers are <MathRenderer text="$a^0 = b^0 = 1$" />, so they disappear from the term.
      </p>
    </>
  );
}

function LetterTile({ letter }: { letter: string }) {
  return (
    <span
      className={`flex h-9 w-9 items-center justify-center rounded-md border-2 text-base font-bold ${
        letter === "b" ? "border-notes-magenta bg-notes-magenta text-white" : "border-notes-blue/60 bg-white text-notes-blue"
      }`}
    >
      {letter}
    </span>
  );
}

// One row per way of picking: the letter taken from each bracket, lined up
// under that bracket, then what those letters multiply to.
function PickTable({ selections }: { selections: string[] }) {
  const n = selections[0].length;
  const columns = `1.5rem repeat(${n}, 2.5rem) 1fr`;
  const productTex = (s: string) =>
    `${powerTex("a", s.split("a").length - 1)}${powerTex("b", s.split("b").length - 1)}`.replace(/[ab]\^0/g, "");

  return (
    <div className="grid items-center gap-x-1 gap-y-1.5" style={{ gridTemplateColumns: columns }}>
      <span />
      {Array.from({ length: n }, (_, j) => (
        <span key={`h-${j}`} className="text-center text-[11px] font-semibold leading-tight text-notes-ink/60">
          {j + 1}
          <br />
          <MathRenderer text="$(a+b)$" />
        </span>
      ))}
      <span />
      {selections.map((s, i) => (
        <div key={s} className="contents">
          <span className="text-right text-xs font-bold text-notes-ink/50">{i + 1}.</span>
          {s.split("").map((letter, j) => (
            <span key={j} className="flex justify-center">
              <LetterTile letter={letter} />
            </span>
          ))}
          <span className="pl-1 text-sm text-notes-ink">
            <span className="hidden sm:inline">
              <MathRenderer text={`$${s.split("").join("\\times ")}$`} />{" "}
            </span>
            <MathRenderer text={`$= ${productTex(s)}$`} />
          </span>
        </div>
      ))}
    </div>
  );
}

function ChoosingGrid({ spec }: { spec: BinomialDiagramSpec }) {
  const { n, choose_r, choose_selections, pascal_rows } = spec;
  const term = `${powerTex("a", n - choose_r)}${powerTex("b", choose_r)}`;
  const ways = choose_selections.length;
  const brackets = Array.from({ length: n }, () => "(a+b)").join("");
  const warmUp = ["aa", "ab", "ba", "bb"];

  return (
    <div className="flex flex-col gap-4 text-sm text-notes-ink">
      <p className="rounded-lg bg-notes-yellow/40 px-3 py-2 font-semibold">
        The big idea: when you multiply out brackets, every term comes from picking ONE letter from EACH bracket and
        multiplying those letters together.
      </p>

      <div>
        <p className="mb-2 font-bold">Warm-up: try it with just 2 brackets</p>
        <p className="mb-2">
          <MathRenderer text="$(a+b)^2 = (a+b)(a+b)$. There are only 4 ways to pick:" />
        </p>
        <PickTable selections={warmUp} />
        <p className="mt-2">
          <MathRenderer text="Picks 2 and 3 both give $ab$, so $ab$ appears 2 times: $(a+b)^2 = a^2 + 2ab + b^2$." />{" "}
          <span className="font-semibold text-notes-pink">The numbers 1, 2, 1 are row 2 of Pascal&apos;s triangle!</span>
        </p>
      </div>

      <div>
        <p className="mb-2 font-bold">
          {/* Two pieces so phones can wrap after the "=" instead of running off the edge. */}
          <MathRenderer text={`Now ${n} brackets: $(a+b)^${n} =$`} /> <MathRenderer text={`$${brackets}$`} />
        </p>
        <p className="mb-2">
          <MathRenderer
            text={`Question: how many ways can we get $${term}$? We need $b$ from ${choose_r} of the brackets and $a$ from the other ${n - choose_r}. Here is every possible way:`}
          />
        </p>
        <PickTable selections={choose_selections} />
      </div>

      <div className="rounded-lg bg-notes-pink/10 px-3 py-2">
        <p className="font-semibold">
          <MathRenderer
            text={`There are ${ways} ways, and every one of them gives $${term}$. Adding them up: ${ways} lots of $${term}$ $= ${ways}${term}$.`}
          />
        </p>
        <p className="mt-1">
          <MathRenderer
            text={`That ${ways} is exactly the ${ways} in row ${n} of Pascal's triangle. Shortcut: instead of listing them, $\\binom{${n}}{${choose_r}}$ ("${n} choose ${choose_r}") counts the ways to choose ${choose_r} brackets out of ${n}: $\\binom{${n}}{${choose_r}} = ${pascal_rows[n][choose_r]}$.`}
          />
        </p>
      </div>
    </div>
  );
}

export default function BinomialDiagram({ spec }: { spec: BinomialDiagramSpec }) {
  return (
    <div className="flex flex-col gap-4">
      <Step number={1} title="Build Pascal's triangle">
        <PascalTriangle spec={spec} />
      </Step>
      <Step number={2} title={`Turn row ${spec.n} into the expansion`}>
        <TermTable spec={spec} />
      </Step>
      <Step number={3} title="Why those numbers? Count the choices">
        <ChoosingGrid spec={spec} />
      </Step>
    </div>
  );
}
