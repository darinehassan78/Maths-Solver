import { request } from "./api";
import type { AvailableTopics, NoteContent, NotesRequest } from "./notesTypes";

export function fetchAvailableNoteTopics(): Promise<AvailableTopics> {
  return request<AvailableTopics>("/api/notes/available");
}

export function fetchSampleNotes(slug: string): Promise<NoteContent> {
  return request<NoteContent>(`/api/notes/sample/${slug}`);
}

export function generateNotes(payload: NotesRequest): Promise<NoteContent> {
  return request<NoteContent>("/api/notes/generate", { method: "POST", body: JSON.stringify(payload) });
}
