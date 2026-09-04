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
  worked_example: WorkedExample;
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
