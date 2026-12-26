from itertools import product
from math import comb, isfinite

from typing import Annotated, Literal

from pydantic import BaseModel, BeforeValidator, model_validator

from app.core.curriculum_data import Curriculum


def _exact_number(value):
    """Lets diagram coordinates be written exactly ("pi/2", "1/3", "sqrt(2)")
    as well as plainly; anything else is left for the float check."""
    if isinstance(value, str):
        import sympy

        try:
            number = float(sympy.N(sympy.sympify(value.replace("^", "**").replace("π", "pi"))))
        except Exception:  # noqa: BLE001 - let pydantic report the bad value
            return value
        return number if isfinite(number) else value
    return value


Num = Annotated[float, BeforeValidator(_exact_number)]


class WorkedExampleStep(BaseModel):
    step_number: int
    work: str  # LaTeX wrapped in $...$/$$...$$
    explanation: str


class WorkedExample(BaseModel):
    prompt: str
    steps: list[WorkedExampleStep]
    result: str  # final boxed result, LaTeX-wrapped
    # When printed, keep the whole example (question to final result) on one
    # page instead of letting it flow across a page break.
    print_keep_together: bool = False


class PracticeQuestion(BaseModel):
    prompt: str
    answer: str  # LaTeX-wrapped final answer, shown behind an expandable reveal


class NotesRequest(BaseModel):
    topic: str
    subtopic: str
    curriculum: Curriculum
    level: str = ""


class GraphPoint(BaseModel):
    x: float
    y: float
    label: str


class QuadraticGraphSpec(BaseModel):
    """Structured plot data for a $y=ax^2+bx+c$ graph, rendered by the
    reusable QuadraticGraph frontend component rather than embedded as an
    image — keeps the graph mathematically exact (computed from a/b/c, not
    hand-drawn) and themeable/responsive like the rest of the notes UI.
    Optional: topics with no quadratic to plot simply omit it.
    """

    a: float
    b: float
    c: float
    x_min: float
    x_max: float
    y_min: float
    y_max: float
    vertex: GraphPoint
    roots: list[GraphPoint] = []
    y_intercept: GraphPoint | None = None
    axis_of_symmetry_x: float


class AreaModelGridSpec(BaseModel):
    """Structured spec for a grid/box-method multiplication diagram (e.g.
    $(x+3)(x+2)$ split into a 2x2 grid of partial products), rendered
    exactly by the AreaModelGrid frontend component from computed data
    rather than left to prose — every cell is independently recomputed and
    checked (see verify_area_model_grid), the same principle as
    QuadraticGraphSpec. Terms/cells are plain SymPy-parseable notation
    (e.g. "x", "3", "x^2", "3x"), NOT full LaTeX — the frontend wraps them
    for KaTeX itself. Optional: topics with nothing to grid-multiply omit it.
    """

    top_terms: list[str]  # across the top, e.g. ["x", "3"]
    side_terms: list[str]  # down the side, e.g. ["x", "2"]
    cells: list[list[str]]  # cells[row][col] = side_terms[row] * top_terms[col]
    result: str  # the fully combined/simplified expression, e.g. "x^2+5x+6"


class BinomialDiagramSpec(BaseModel):
    """Structured spec for the three-panel Binomial Theorem picture, rendered
    by the BinomialDiagram frontend component: (1) Pascal's triangle up to
    row n with one "add the two above" example marked, (2) row n lined up
    term by term against the expansion of $(a+b)^n$, and (3) every way of
    choosing $b$ from `choose_r` of the n brackets, which is why that
    coefficient is what it is. The numbers are checked on construction, so a
    wrong triangle or a missing/duplicate selection can't reach the page.
    """

    n: int
    pascal_rows: list[list[int]]  # rows 0..n inclusive
    addition_example: tuple[int, int]  # (row, position) of a number shown as the sum of the two above it
    choose_r: int
    choose_selections: list[str]  # every length-n string of "a"/"b" with exactly choose_r "b"s

    @model_validator(mode="after")
    def _check_numbers(self):
        n, rows = self.n, self.pascal_rows
        if len(rows) != n + 1:
            raise ValueError("pascal_rows must hold rows 0..n")
        for i, row in enumerate(rows):
            if row != [comb(i, k) for k in range(i + 1)]:
                raise ValueError(f"pascal_rows[{i}] is not row {i} of Pascal's triangle")
        row, pos = self.addition_example
        if not (1 <= row <= n and 0 < pos < row):
            raise ValueError("addition_example must point at an inner number (not a 1 on the edge)")
        expected = {"".join(c) for c in product("ab", repeat=n) if c.count("b") == self.choose_r}
        if len(self.choose_selections) != len(expected) or set(self.choose_selections) != expected:
            raise ValueError("choose_selections must list every way to pick b from choose_r brackets, once each")
        return self


class DiagramFunction(BaseModel):
    expression: str  # SymPy-parseable, e.g. "x**3 - 3*x", "1/x", "(x+2)**2 - 1"
    label: str = ""
    dashed: bool = False  # e.g. a boundary NOT included in an inequality region


class DiagramShade(BaseModel):
    """Shaded region on a function graph. `side`: "above"/"below" curve
    `curve`, "to_axis" (between the curve and the x-axis), or "between"
    curve `curve` and curve `other_curve`. Optional x-limits narrow it."""

    curve: int = 0
    side: Literal["above", "below", "to_axis", "between"]
    other_curve: int | None = None
    x_from: Num | None = None
    x_to: Num | None = None
    label: str = ""


class DiagramPoint(BaseModel):
    x: Num
    y: Num
    label: str = ""


class NumberLinePoint(BaseModel):
    value: str  # SymPy-parseable exact value, e.g. "sqrt(72)", "-3/2", "8**(2/3)"
    label: str = ""
    open: bool = False  # open circle = value excluded


class NumberLineInterval(BaseModel):
    start: str | None = None  # None = extends to minus infinity
    end: str | None = None  # None = extends to plus infinity
    include_start: bool = False
    include_end: bool = False
    label: str = ""


class HistogramClass(BaseModel):
    lower: float  # class BOUNDARY, not limit
    upper: float
    frequency: float


class BoxPlotSeries(BaseModel):
    label: str
    data: list[float]
    outlier_k: float | None = None  # e.g. 1.5 -> outliers beyond Q1 - 1.5 IQR / Q3 + 1.5 IQR


class OverlayLine(BaseModel):
    """A straight line drawn on a function graph between two points, e.g. a
    gradient triangle's run/rise, an iteration staircase or an amplitude
    marker. `arrow` puts an arrowhead at (x2, y2)."""

    x1: Num
    y1: Num
    x2: Num
    y2: Num
    label: str = ""
    dashed: bool = False
    arrow: bool = False
    colour: str = "ink"


class GeoPoint(BaseModel):
    name: str  # referenced by segments/polygons/circles/angles
    x: Num
    y: Num
    label: str | None = None  # None = use the name; "" = no label
    dot: bool = True
    colour: str = "ink"  # dot colour
    size: float = 1.0  # dot size multiplier (e.g. 2.5 for counters in a dot pattern)


class GeoSegment(BaseModel):
    start: str
    end: str
    label: str = ""  # a number here (optionally + unit) must equal the true length
    style: Literal["solid", "dashed", "thick", "arrow", "double_arrow"] = "solid"
    colour: str = "ink"
    # False for a network (graph theory) edge, whose number is a weight, not a
    # length: the label is then not checked against the drawn length.
    to_scale: bool = True


class GeoPolygon(BaseModel):
    points: list[str]
    colour: str = "blue"  # translucent fill


class GeoCircle(BaseModel):
    center: str
    radius: Num | None = None
    through: str | None = None  # alternative to radius: a point on the circle
    dashed: bool = False
    colour: str = "ink"


class GeoAngle(BaseModel):
    at: str  # vertex
    start: str  # the angle sweeps from ray at->start to ray at->end (the smaller angle)
    end: str
    label: str = ""  # a number of degrees here must equal the true angle
    right: bool = False  # draw a right-angle square instead of an arc
    colour: str = "magenta"


class GeoText(BaseModel):
    x: float
    y: float
    text: str
    colour: str = "ink"


class TreeNode(BaseModel):
    label: str
    prob: str = ""  # probability on the branch INTO this node, e.g. "3/5", "0.4"
    children: list["TreeNode"] = []


TreeNode.model_rebuild()


class BarModelPart(BaseModel):
    label: str = ""
    value: Num
    colour: str = "blue"


class BarModelRow(BaseModel):
    label: str = ""
    parts: list[BarModelPart]


class CategoryValue(BaseModel):
    label: str
    value: Num


class ScatterGuide(BaseModel):
    """A reading line on a connected (cumulative frequency) graph: from the
    y-axis at `y` across to the curve, then down to the x-axis. The x it
    lands on is computed."""

    y: Num
    label: str = ""


class ComputedNumberLinePoint(BaseModel):
    value: float
    label: str
    open: bool


class ComputedInterval(BaseModel):
    start: float | None
    end: float | None
    include_start: bool
    include_end: bool
    label: str


class ComputedBar(BaseModel):
    lower: float
    upper: float
    frequency: float
    frequency_density: float


class ComputedBox(BaseModel):
    label: str
    low_whisker: float
    q1: float
    median: float
    q3: float
    high_whisker: float
    outliers: list[float] = []


class ComputedStemRow(BaseModel):
    stem: int
    leaves: list[int]


class ComputedShade(BaseModel):
    points: list[list[float]]  # closed polygon in graph coordinates
    label: str = ""


class NoteDiagram(BaseModel):
    """One accurate, to-scale picture for the "Picture it" section. Newton
    only says WHAT to draw (the inputs below); every number actually drawn
    (curve samples, intersections, frequency densities, quartiles, stem
    rows, ...) is computed by app/services/note_diagrams.py and stored in
    the `computed`-style fields, so the picture can never disagree with the
    maths. Kinds:
      function_graph  - functions (+ optional window, shading, marked points, intersections)
      function_grid   - 2-4 small function_graph panels side by side (e.g. how a sign change flips a curve)
      number_line     - exact points and intervals on a scaled line
      histogram       - classes (boundaries + frequencies); heights = frequency density
      box_plot        - raw data per series; quartiles by the Edexcel discrete-data rule
      stem_and_leaf   - raw data and the stem unit
      flowchart       - ordered steps (optionally a cycle)
      geometry        - named points, segments, polygons, circles, angle marks, drawn to one equal scale
      triangle        - a triangle solved from its given sides/angles, then drawn like geometry
      venn            - 2 or 3 sets with a label/count in each region
      tree            - probability tree (branch probabilities, leaf products computed) or factor tree
      scatter         - plotted points; optional least-squares line, or joined up (cumulative frequency)
      bar_chart       - category bars, or a binomial distribution computed from n and p
      dot_plot        - stacked dots per value, with mean/median/mode computed and marked
      bar_model       - proportional bar(s) split into parts (ratio, fractions)
    """

    kind: Literal[
        "function_graph", "function_grid", "number_line", "histogram", "box_plot", "stem_and_leaf", "flowchart",
        "geometry", "triangle", "venn", "tree", "scatter", "bar_chart", "dot_plot", "bar_model",
    ]
    title: str = ""
    caption: str = ""

    # function_graph inputs
    functions: list[DiagramFunction] = []
    x_min: Num | None = None
    x_max: Num | None = None
    y_min: Num | None = None
    y_max: Num | None = None
    shade: list[DiagramShade] = []
    marked_points: list[DiagramPoint] = []
    show_intersections: bool = False
    # which automatic features get a dot and label (None = all of them);
    # e.g. ["roots"] on a busy cubic, [] on a family of curves
    features: list[Literal["roots", "y_intercept", "turning_points", "asymptotes"]] | None = None
    # x is an angle in degrees: ticks at multiples of 90° (45° on short
    # ranges), written with a degree sign. Expressions still take x in
    # degrees, e.g. "sin(pi*x/180)".
    x_degrees: bool = False
    overlay_lines: list[OverlayLine] = []
    # geometry inputs (also the axes switch for scatter)
    points: list[GeoPoint] = []
    segments: list[GeoSegment] = []
    polygons: list[GeoPolygon] = []
    circles: list[GeoCircle] = []
    angles: list[GeoAngle] = []
    texts: list[GeoText] = []
    axes: bool = False  # geometry: draw numbered x/y axes and a grid (vectors, Argand diagrams)
    unit: str = ""  # geometry/triangle: unit for length labels, e.g. "cm"
    # triangle inputs: vertices ["A","B","C"]; give enough of side_lengths
    # ({"AB": 5}) and angle_sizes ({"A": 35}, degrees) to fix the triangle
    vertices: list[str] = []
    side_lengths: dict[str, Num] = {}
    angle_sizes: dict[str, Num] = {}
    side_labels: dict[str, str] = {}
    angle_labels: dict[str, str] = {}
    side_colours: dict[str, str] = {}
    # venn inputs
    sets: list[str] = []
    regions: dict[str, str] = {}  # "A" (A only), "AB" (A and B only), "ABC", "none" (outside all)
    shade_regions: list[str] = []
    # tree inputs
    tree: list[TreeNode] = []
    tree_mode: Literal["probability", "factor"] = "probability"
    # scatter inputs
    xy: list[list[Num]] = []
    connect: bool = False
    regression: bool = False
    guides: list[ScatterGuide] = []
    y_label: str = ""
    # bar_chart inputs
    categories: list[CategoryValue] = []
    binomial_n: int | None = None
    binomial_p: float | None = None
    highlight: list[str] = []  # category labels drawn in the accent colour
    # dot_plot uses `series` (box_plot) and marks these statistics
    show_stats: list[Literal["mean", "median", "mode"]] = []
    # bar_model inputs
    model_rows: list[BarModelRow] = []
    # function_grid inputs: each panel is itself a function_graph diagram
    panels: list["NoteDiagram"] = []
    # number_line inputs
    line_points: list[NumberLinePoint] = []
    intervals: list[NumberLineInterval] = []
    # histogram inputs
    classes: list[HistogramClass] = []
    x_label: str = ""
    # box_plot inputs
    series: list[BoxPlotSeries] = []
    # stem_and_leaf inputs
    data: list[float] = []
    stem_unit: float = 10
    key: str = ""
    # flowchart inputs
    steps: list[str] = []
    cyclic: bool = False

    # ---- computed by the backend, never supplied by the LLM ----
    graph: dict | None = None  # app.schemas.solve.MultiFunctionGraphSpec, as a dict
    intersections: list[DiagramPoint] = []
    shade_polygons: list[ComputedShade] = []
    number_line_points: list[ComputedNumberLinePoint] = []
    number_line_intervals: list[ComputedInterval] = []
    line_min: float | None = None
    line_max: float | None = None
    bars: list[ComputedBar] = []
    boxes: list[ComputedBox] = []
    stem_rows: list[ComputedStemRow] = []
    # geometry/triangle: resolved shapes in drawing coordinates (see note_diagrams._geometry)
    geo: dict | None = None
    # tree: the same nodes with leaf outcomes (path products / prime check) filled in
    tree_leaves: list[dict] = []
    # scatter: least-squares line y = a + b x and Pearson's r; guide landing x values
    fit: dict | None = None
    guide_x: list[float] = []
    # bar_chart: final (label, value) bars; dot_plot: per-series statistics
    chart_bars: list[CategoryValue] = []
    stats: list[dict] = []
    # bar_model: total of each row
    row_totals: list[float] = []

    @model_validator(mode="before")
    @classmethod
    def _shade_curve_by_formula(cls, data):
        """Accept a shade's curve given as the function's formula ("sqrt(x)")
        instead of its index in `functions`."""
        if isinstance(data, dict) and data.get("shade") and data.get("functions"):
            formulas = [str((f or {}).get("expression", "")).replace(" ", "") for f in data["functions"] if isinstance(f, dict)]
            for s in data["shade"]:
                for key in ("curve", "other_curve"):
                    value = s.get(key) if isinstance(s, dict) else None
                    if isinstance(value, str) and value.replace(" ", "") in formulas:
                        s[key] = formulas.index(value.replace(" ", ""))
        return data


NoteDiagram.model_rebuild()


class NoteContent(BaseModel):
    """The 15 required sections for one revision-notes topic. Deliberately
    flat and JSON-serialisable so the exact same shape can be produced live
    by `notes_agent` or loaded from a static, hand-verified content file
    (see `app/content/`) — the frontend doesn't need to know which.
    """

    # 1 + 15. Identity / labels
    topic_title: str
    topic: str = ""  # broad taxonomy bucket this subtopic lives under, e.g. "Algebra" (from app.core.curriculum_data.TOPICS)
    curriculum: str  # the curriculum/level these notes are written/pitched at
    level: str
    # Every curriculum (from app.core.curriculum_data.Curriculum) that
    # includes this topic in its own syllabus — not just the one the notes
    # are pitched at. Lets a student on a different syllabus see at a
    # glance that this topic is still relevant to them.
    applicable_curricula: list[str] = []
    difficulty: str  # "foundation" | "standard" | "challenging"

    # 2. Why this topic matters
    why_it_matters: str

    # 3. Key ideas
    key_ideas: list[str]

    # 4. Essential formulas
    formulas: list[str]  # each LaTeX-wrapped, e.g. "$$x^2+bx = (x+\\tfrac{b}{2})^2-\\tfrac{b^2}{4}$$"

    # 5. Visual explanation (text description, always present) plus an
    # optional exact plotted graph illustrating the same description.
    visual_explanation: str
    graph: QuadraticGraphSpec | None = None
    area_model_grid: AreaModelGridSpec | None = None
    binomial_diagram: BinomialDiagramSpec | None = None
    # Accurate, computed diagrams for "Picture it" (see NoteDiagram).
    diagrams: list[NoteDiagram] = []

    # 6. Step-by-step worked example
    worked_example: WorkedExample
    # Further worked examples, shown after the main one (easy to hard).
    extra_worked_examples: list[WorkedExample] = []

    # A short two-page revision sheet: the frontend uses a tighter two-column
    # layout and leaves out the long-form "Why the method works" section.
    compact: bool = False

    # 7. Why the method works
    why_the_method_works: str

    # 8. Common mistakes
    common_mistakes: list[str]

    # 9. Exam tips
    exam_tips: list[str]

    # 10. Calculator guidance (optional — not every topic needs it)
    calculator_guidance: str | None = None

    # 11. Memory trick
    memory_trick: str

    # 12 + 13. Practice
    quick_practice: PracticeQuestion
    challenge_question: PracticeQuestion

    # Verification metadata (populated by notes_service, not the agent itself)
    verified: bool = False
    verification_notes: list[str] = []


class MethodEntry(BaseModel):
    """One method inside a MethodsGuideContent (e.g. one row of a
    "factorising methods" toolkit page) — a recognisable trigger, a mini
    worked example, and its own common pitfall, but not a full 15-section
    NoteContent, since several of these sit on one page together.
    """

    name: str
    when_to_use: str  # short, concrete recognition rule
    formula: str | None = None  # LaTeX-wrapped general pattern, when there is one
    mini_example: WorkedExample
    common_pitfall: str
    see_also_slug: str | None = None  # link to a full dedicated page for this method, if one exists


class MethodsGuideContent(BaseModel):
    """A survey/toolkit page comparing several methods for the same kind of
    problem (e.g. "Factorising Methods": common factor, product-sum,
    difference of two squares, slip and slide, completing the square) —
    structurally different from NoteContent (one topic, one worked example)
    because the whole point is showing several methods side by side with a
    decision guide for picking between them, so it gets its own schema and
    template rather than being force-fit into the single-topic shape.
    """

    topic_title: str  # kept as topic_title (not guide_title) so it slots into the same landing-page card listing as NoteContent
    topic: str = ""  # broad taxonomy bucket, e.g. "Algebra"
    curriculum: str
    level: str
    applicable_curricula: list[str] = []
    difficulty: str = "reference"

    why_it_matters: str
    decision_guide: list[str]  # ordered checklist: "is it X? use method A. else is it Y? ..."
    methods: list[MethodEntry]
    memory_trick: str

    quick_practice: PracticeQuestion
    challenge_question: PracticeQuestion

    verified: bool = False
    verification_notes: list[str] = []
