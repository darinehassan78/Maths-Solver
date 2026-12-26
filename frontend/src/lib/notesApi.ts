import { request } from "./api";
import type {
  AvailableTopics,
  MethodsGuideContent,
  NoteContent,
  NotesRequest,
  SyllabusResponse,
  TextbookCourse,
} from "./notesTypes";

export function fetchAvailableNoteTopics(): Promise<AvailableTopics> {
  return request<AvailableTopics>("/api/notes/available");
}

export function fetchSampleNotes(slug: string): Promise<NoteContent> {
  return request<NoteContent>(`/api/notes/sample/${slug}`);
}

export function fetchMethodsGuide(slug: string): Promise<MethodsGuideContent> {
  return request<MethodsGuideContent>(`/api/notes/methods-guide/${slug}`);
}

export function generateNotes(payload: NotesRequest): Promise<NoteContent> {
  return request<NoteContent>("/api/notes/generate", { method: "POST", body: JSON.stringify(payload) });
}

export function fetchTextbookCourses(): Promise<{ courses: TextbookCourse[] }> {
  return request<{ courses: TextbookCourse[] }>("/api/notes/courses");
}

// The syllabus never changes while the app is open, so one request serves
// the landing page and every notes page's section ribbon.
let syllabusPromise: Promise<SyllabusResponse> | null = null;
export function fetchSyllabus(): Promise<SyllabusResponse> {
  syllabusPromise ??= request<SyllabusResponse>("/api/notes/syllabus").catch((err) => {
    syllabusPromise = null;
    throw err;
  });
  return syllabusPromise;
}

export function fetchCoursePage(courseId: string, slug: string): Promise<NoteContent> {
  return request<NoteContent>(`/api/notes/courses/${courseId}/${slug}`);
}
