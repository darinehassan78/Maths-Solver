export type TeachingMode =
  | "teach_me"
  | "exam_solution"
  | "hint"
  | "check_my_work"
  | "similar_question";

export interface ImageInput {
  base64_data: string;
  media_type: string;
}

export interface SolveRequest {
  question_text?: string | null;
  image?: ImageInput | null;
  curriculum: string;
  level?: string | null;
  topic?: string | null;
  teaching_mode: TeachingMode;
}

export interface SolutionStep {
  step_number: number;
  work: string;
  explanation: string;
}

export interface Classification {
  curriculum: string;
  level: string;
  topic: string;
  subtopic: string;
  difficulty: string;
}

export interface VerificationResult {
  is_correct: boolean;
  issues: string[];
  independent_final_answer: string | null;
  corrected_final_answer: string | null;
  deterministic_checks: Record<string, unknown>[];
  revised: boolean;
}

export interface KnowledgeCitation {
  source_title: string;
  source_url: string;
  similarity: number;
}

export interface ExtractedFromImage {
  extracted_question_text: string;
  latex_equations: string[];
  diagram_description: string | null;
  table_markdown: string | null;
  transcription_confidence: string;
  ambiguities: string[];
}

export interface SolveResponse {
  classification: Classification;
  given: string;
  find: string;
  method_chosen: string;
  method_rationale: string;
  command_term: string | null;
  steps: SolutionStep[];
  calculation_check: string;
  final_answer: string;
  why_method_works: string;
  alternative_methods: string[];
  calculator_notes: string | null;
  uncertainty_notes: string | null;
  verification: VerificationResult;
  knowledge_citations: KnowledgeCitation[];
  teaching_mode: TeachingMode;
  extracted_from_image: ExtractedFromImage | null;
}

export interface ExtractImageResponse extends ExtractedFromImage {}

export interface CheckWorkRequest {
  question_text: string;
  student_work_text?: string | null;
  student_work_image?: ImageInput | null;
  curriculum: string;
  level?: string | null;
}

export interface CheckWorkResponse {
  student_approach_summary: string;
  first_error_step: string | null;
  error_explanation: string | null;
  correction: string | null;
  is_fully_correct: boolean;
  overall_feedback: string;
}

export interface SimilarQuestionRequest {
  original_question_text: string;
  curriculum: string;
  level?: string | null;
  topic?: string | null;
}

export interface SimilarQuestionResponse {
  new_question: string;
  topic: string;
  tests_concept: string;
  difficulty: string;
}

export interface MetaOptions {
  curricula: string[];
  topics: string[];
  teaching_modes: { value: TeachingMode; label: string }[];
  tutor_modes: { value: string; label: string }[];
}
