import { request } from "./api";
import type { TutorGreeting, TutorMessageRequest, TutorMessageResponse } from "./tutorTypes";

export function fetchTutorGreeting(): Promise<TutorGreeting> {
  return request<TutorGreeting>("/api/tutor/greeting");
}

export function sendTutorMessage(payload: TutorMessageRequest): Promise<TutorMessageResponse> {
  return request<TutorMessageResponse>("/api/tutor/message", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
