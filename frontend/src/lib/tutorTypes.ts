// Types for Ada, the AI Maths Tutor. Kept in its own file from types.ts
// (Logic) and notesTypes.ts (Newton) for the same reason those two are
// split — a separate feature, even though all three share MathRenderer and
// the backend's curriculum/verification layer. active_problem/active_notes
// reuse those two files' shapes directly since they ARE Logic's/Newton's
// own verified output, just cached on the tutor conversation.
import type { ImageInput, SolveResponse } from "./types";
import type { NoteContent } from "./notesTypes";
import type { Question as RevisionQuestion } from "./assessmentsTypes";

export type TutorMode = "guided" | "explain" | "quick" | "teach_me" | "revision";
export type TurnIntent = "new_problem" | "teach_topic" | "continue" | "start_revision";

export interface TutorTurn {
  role: "student" | "tutor";
  text: string;
}

export interface WhiteboardBlock {
  id: string;
  kind: "equation" | "annotation" | "note";
  latex: string | null;
  text: string | null;
  label: string | null;
}

export interface TutorMessageRequest {
  conversation: TutorTurn[];
  student_message: string;
  image?: ImageInput | null;
  curriculum: string;
  level?: string | null;
  mode: TutorMode;
  turn_intent: TurnIntent;
  notes_slug?: string | null;
  topic?: string | null;
  subtopic?: string | null;
  active_problem?: SolveResponse | null;
  active_notes?: NoteContent | null;
  active_question?: RevisionQuestion | null;
  revealed_step_index: number;
}

export interface TutorMessageResponse {
  speech: string;
  whiteboard: WhiteboardBlock[];
  revealed_step_index: number;
  mode: TutorMode;
  awaiting_student: boolean;
  quick_replies: string[];
  intent: string;
  active_problem: SolveResponse | null;
  active_notes: NoteContent | null;
  active_question: RevisionQuestion | null;
}

export interface TutorGreeting {
  speech: string;
  quick_replies: string[];
}
