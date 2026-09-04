import { request } from "./api";
import type {
  AssessmentSpec,
  GeneratedAssessment,
  MarkResult,
  Question,
  RevisionSpec,
  StudentFeedback,
  StudentResponse,
  VerifiedCurriculumTree,
} from "./assessmentsTypes";

export function fetchCurriculumMap(): Promise<VerifiedCurriculumTree> {
  return request<VerifiedCurriculumTree>("/api/assessments/curriculum-map");
}

export function startRevision(spec: RevisionSpec): Promise<Question[]> {
  return request<Question[]>("/api/assessments/revision", { method: "POST", body: JSON.stringify(spec) });
}

export function createAssessment(spec: AssessmentSpec): Promise<GeneratedAssessment> {
  return request<GeneratedAssessment>("/api/assessments/assessment", { method: "POST", body: JSON.stringify(spec) });
}

export function fetchDiagnostic(curriculum: string, year_grade: string, course: string, subtopic: string): Promise<Question[]> {
  const params = new URLSearchParams({ curriculum, year_grade, course, subtopic });
  return request<Question[]>(`/api/assessments/diagnostic?${params.toString()}`);
}

export function markAnswer(response: StudentResponse): Promise<MarkResult> {
  return request<MarkResult>("/api/assessments/mark", { method: "POST", body: JSON.stringify(response) });
}

export function fetchFeedback(responses: StudentResponse[]): Promise<StudentFeedback> {
  return request<StudentFeedback>("/api/assessments/feedback", { method: "POST", body: JSON.stringify(responses) });
}
