// Types for the Assessments & Revision feature. Kept in its own file, not
// merged into notesTypes.ts or types.ts — a third, independent agent-like
// surface with its own data shapes, mirroring how notesTypes.ts is kept
// separate from the Maths Tutor's own types.ts.

export interface WorkedSolutionStep {
  step_number: number;
  work: string;
  explanation: string;
}

export interface MarkSchemePoint {
  code: string;
  marks: number;
  description: string;
}

export interface DiagramSpec {
  kind: string;
  data: Record<string, unknown>;
  caption: string | null;
}

export interface Question {
  id: string;
  curriculum: string;
  exam_board: string;
  qualification: string;
  year_grade: string;
  course: string;
  topic: string;
  subtopic: string;
  difficulty: number;
  difficulty_label: string;
  question_type: string;
  calculator_allowed: boolean;
  marks: number;
  estimated_minutes: number;
  skills: string[];
  prerequisites: string[];
  question: string;
  answer: string;
  answer_type: string;
  accepted_equivalents: string[];
  worked_solution: WorkedSolutionStep[];
  mark_scheme: MarkSchemePoint[];
  common_mistakes: string[];
  teacher_notes: string;
  diagram: DiagramSpec | null;
  options: string[] | null;
  correct_option_index: number | null;
  curriculum_validated: boolean;
  year_validated: boolean;
  math_validated: boolean;
  exam_style_validated: boolean;
  verification_notes: string[];
}

// Curriculum -> Year/Grade -> Course -> Topic -> [Subtopics], as returned
// by GET /api/assessments/curriculum-map. Only ever contains VERIFIED
// combinations — the frontend selector must never offer anything outside
// this tree.
export interface VerifiedCurriculumTree {
  [curriculum: string]: {
    exam_board: string;
    qualification: string;
    years: {
      [yearGrade: string]: {
        courses: {
          [course: string]: {
            topics: {
              [topic: string]: string[]; // subtopics
            };
          };
        };
      };
    };
  };
}

export interface RevisionSpec {
  curriculum: string;
  year_grade: string;
  course: string;
  topic?: string;
  subtopic?: string;
  difficulties?: number[];
  count: number;
  calculator_allowed?: boolean;
  question_types?: string[];
  exclude_ids?: string[];
}

export type AssessmentType =
  | "topic_test"
  | "mixed_topic_test"
  | "term_assessment"
  | "end_of_year_assessment"
  | "diagnostic_assessment"
  | "challenge_assessment";

export interface AssessmentSpec {
  assessment_type: AssessmentType;
  curriculum: string;
  year_grade: string;
  course: string;
  topics?: string[];
  subtopics?: string[];
  target_marks: number;
  difficulty_weights?: Record<number, number>;
  calculator_allowed?: boolean;
  exclude_ids?: string[];
}

export interface GeneratedAssessment {
  title: string;
  assessment_type: string;
  curriculum: string;
  exam_board: string;
  qualification: string;
  year_grade: string;
  course: string;
  calculator_allowed: boolean | null;
  total_marks: number;
  estimated_minutes: number;
  questions: Question[];
  difficulty_breakdown: Record<string, number>;
  topic_breakdown: Record<string, number>;
  unverified_topics_excluded: string[];
}

export interface StudentResponse {
  question_id: string;
  student_answer: string;
}

export interface MarkResult {
  question_id: string;
  correct: boolean;
  marks_awarded: number;
  marks_available: number;
  feedback: string;
}

export interface DiagnosticFinding {
  subtopic: string;
  status: "secure" | "needs_revision" | "prerequisite_gap";
  likely_prerequisite_gaps: string[];
}

export interface StudentFeedback {
  score: number;
  total_marks: number;
  percentage: number;
  strong_areas: string[];
  needs_revision: string[];
  prerequisite_weaknesses: string[];
  recommended_next_revision: string[];
  diagnostic_findings: DiagnosticFinding[];
}
