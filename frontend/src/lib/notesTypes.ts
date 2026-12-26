// Types for the Maths Notes Creator agent. Kept in a separate file from
// types.ts (the Maths Tutor's own types) so the two agents stay clearly
// separated on the frontend too, even though they share MathRenderer,
// the API client base, and the backend's curriculum/verification layer.

export interface WorkedExampleStep {
  step_number: number;
  work: string;
  explanation: string;
}

export interface WorkedExample {
  prompt: string;
  steps: WorkedExampleStep[];
  result: string;
  print_keep_together?: boolean;
}

export interface PracticeQuestion {
  prompt: string;
  answer: string;
}

export interface GraphPoint {
  x: number;
  y: number;
  label: string;
}

export interface QuadraticGraphSpec {
  a: number;
  b: number;
  c: number;
  x_min: number;
  x_max: number;
  y_min: number;
  y_max: number;
  vertex: GraphPoint;
  roots: GraphPoint[];
  y_intercept: GraphPoint | null;
  axis_of_symmetry_x: number;
}

export interface AreaModelGridSpec {
  top_terms: string[];
  side_terms: string[];
  cells: string[][];
  result: string;
}

export interface BinomialDiagramSpec {
  n: number;
  pascal_rows: number[][];
  addition_example: [number, number];
  choose_r: number;
  choose_selections: string[];
}

export interface NoteContent {
  topic_title: string;
  topic: string;
  curriculum: string;
  level: string;
  applicable_curricula: string[];
  difficulty: string;
  why_it_matters: string;
  key_ideas: string[];
  formulas: string[];
  visual_explanation: string;
  graph: QuadraticGraphSpec | null;
  area_model_grid: AreaModelGridSpec | null;
  binomial_diagram?: BinomialDiagramSpec | null;
  diagrams?: NoteDiagram[];
  worked_example: WorkedExample;
  extra_worked_examples?: WorkedExample[];
  compact?: boolean;
  why_the_method_works: string;
  common_mistakes: string[];
  exam_tips: string[];
  calculator_guidance: string | null;
  memory_trick: string;
  quick_practice: PracticeQuestion;
  challenge_question: PracticeQuestion;
  verified: boolean;
  verification_notes: string[];
}

export interface NotesRequest {
  topic: string;
  subtopic: string;
  curriculum: string;
  level?: string;
}

// A "toolkit" page comparing several methods side by side (e.g.
// Factorising Methods) — structurally different from NoteContent (one
// topic, one worked example), so it gets its own shape and template.
export interface MethodEntry {
  name: string;
  when_to_use: string;
  formula: string | null;
  mini_example: WorkedExample;
  common_pitfall: string;
  see_also_slug: string | null;
}

export interface MethodsGuideContent {
  topic_title: string;
  topic: string;
  curriculum: string;
  level: string;
  applicable_curricula: string[];
  difficulty: string;
  why_it_matters: string;
  decision_guide: string[];
  methods: MethodEntry[];
  memory_trick: string;
  quick_practice: PracticeQuestion;
  challenge_question: PracticeQuestion;
  verified: boolean;
  verification_notes: string[];
}

export interface AvailableTopicSummary {
  slug: string;
  topic: string;
  topic_title: string;
  curriculum: string;
  applicable_curricula: string[];
  level: string;
  difficulty: string;
  kind: "topic" | "guide";
}

export interface AvailableTopics {
  slugs: string[];
  topics: AvailableTopicSummary[];
}

// The finished library in syllabus order (GET /api/notes/syllabus):
// curriculum -> numbered, colour-coded section -> group -> page. Planned
// syllabus topics with no page yet have slug null and available false.
export interface SyllabusItem {
  slug: string | null;
  title: string;
  kind: "topic" | "guide" | "course" | "planned";
  difficulty: string | null;
  available: boolean;
  href: string | null; // library page, or a textbook-course page (kind "course")
}

export interface SyllabusSection {
  number: number;
  title: string;
  colour: string;
  groups: { title: string; items: SyllabusItem[] }[];
}

export interface SyllabusResponse {
  curricula: Record<string, SyllabusSection[]>;
  page_sections: Record<string, { title: string; colour: string }>;
}

// Textbook courses (GET /api/notes/courses): Newton-written notes that
// follow one textbook chapter by chapter, kept apart from the finished
// library above. `available` is false until that page has been written.
export interface CoursePageSummary {
  slug: string;
  sections: string;
  topic: string;
  title: string;
  difficulty: string | null;
  available: boolean;
}

export interface CourseChapter {
  number: number;
  title: string;
  pages: CoursePageSummary[];
}

export interface CourseBook {
  id: string;
  title: string;
  level: string;
  colour: string;
  chapters: CourseChapter[];
}

export interface TextbookCourse {
  id: string;
  title: string;
  curriculum: string;
  applicable_curricula: string[];
  books: CourseBook[];
}

// Accurate "Picture it" diagrams (backend: app/schemas/notes.py NoteDiagram).
// Newton supplies only the inputs; every drawn number below was computed
// by app/services/note_diagrams.py.
export interface TreeNode {
  label: string;
  prob: string;
  children: TreeNode[];
}

export interface GeoData {
  points: { name: string; x: number; y: number; label: string; dot: boolean; colour?: string; size?: number }[];
  segments: { x1: number; y1: number; x2: number; y2: number; label: string; style: string; colour: string; length: number; name: string }[];
  polygons: { points: number[][]; colour: string }[];
  circles: { cx: number; cy: number; r: number; dashed: boolean; colour: string }[];
  angles: { x: number; y: number; ax: number; ay: number; bx: number; by: number; label: string; right: boolean; colour: string; size: number; name: string }[];
  texts: { x: number; y: number; text: string; colour: string }[];
  axes: boolean;
  x_min: number;
  x_max: number;
  y_min: number;
  y_max: number;
}

export interface NoteDiagram {
  kind:
    | "function_graph" | "function_grid" | "number_line" | "histogram" | "box_plot" | "stem_and_leaf" | "flowchart"
    | "geometry" | "triangle" | "venn" | "tree" | "scatter" | "bar_chart" | "dot_plot" | "bar_model";
  title: string;
  caption: string;
  functions: { expression: string; label: string; dashed: boolean }[];
  x_label: string;
  key: string;
  steps: string[];
  cyclic: boolean;
  graph: import("./types").FunctionGraphSpec | null;
  intersections: { x: number; y: number; label: string }[];
  marked_points: { x: number; y: number; label: string }[];
  shade_polygons: { points: number[][]; label: string }[];
  number_line_points: { value: number; label: string; open: boolean }[];
  number_line_intervals: {
    start: number | null;
    end: number | null;
    include_start: boolean;
    include_end: boolean;
    label: string;
  }[];
  line_min: number | null;
  line_max: number | null;
  bars: { lower: number; upper: number; frequency: number; frequency_density: number }[];
  boxes: {
    label: string;
    low_whisker: number;
    q1: number;
    median: number;
    q3: number;
    high_whisker: number;
    outliers: number[];
  }[];
  stem_rows: { stem: number; leaves: number[] }[];
  panels: NoteDiagram[];
  overlay_lines: { x1: number; y1: number; x2: number; y2: number; label: string; dashed: boolean; arrow: boolean; colour: string }[];
  y_label: string;
  geo: GeoData | null;
  sets: string[];
  regions: Record<string, string>;
  shade_regions: string[];
  tree: TreeNode[];
  tree_mode: "probability" | "factor";
  tree_leaves: { path: string[]; probability?: string; value?: number; prime?: number }[];
  xy: number[][];
  connect: boolean;
  fit: { a: number; b: number; r: number } | null;
  guides: { y: number; label: string }[];
  guide_x: number[];
  chart_bars: { label: string; value: number }[];
  highlight: string[];
  series: { label: string; data: number[] }[];
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  stats: any[];
  show_stats: ("mean" | "median" | "mode")[];
  model_rows: { label: string; parts: { label: string; value: number; colour: string }[] }[];
  row_totals: number[];
}
