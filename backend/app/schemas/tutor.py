from typing import Literal

from pydantic import BaseModel

from app.assessments.schemas import Question as RevisionQuestion
from app.core.curriculum_data import Curriculum, TutorMode
from app.schemas.notes import NoteContent
from app.schemas.solve import ImageInput, SolveResponse

TurnIntent = Literal["new_problem", "teach_topic", "continue", "start_revision"]


class TutorTurn(BaseModel):
    """One turn of the conversation so far, as held in the frontend's own
    state and replayed back on every request — the backend keeps no
    conversation state of its own (see services/tutor_service.py docstring).
    """

    role: Literal["student", "tutor"]
    text: str


class WhiteboardBlock(BaseModel):
    """One piece of content Ada adds to the whiteboard this turn. `kind`
    drives frontend styling only; `latex` is expected to already be
    delimited ($...$/$$...$$) the same way every other agent's output is.
    """

    id: str
    kind: Literal["equation", "annotation", "note"]
    latex: str | None = None
    text: str | None = None
    label: str | None = None


class TutorMessageRequest(BaseModel):
    conversation: list[TutorTurn] = []
    student_message: str
    image: ImageInput | None = None
    curriculum: Curriculum
    level: str | None = None
    mode: TutorMode = TutorMode.GUIDED
    turn_intent: TurnIntent = "continue"

    # Only used when turn_intent == "teach_topic" — the frontend resolves
    # these via the same /api/notes/available listing Newton's own landing
    # page uses, rather than the backend guessing a topic from free text.
    notes_slug: str | None = None
    topic: str | None = None
    subtopic: str | None = None

    # Cached context from earlier in the SAME conversation, echoed back by
    # the frontend so the backend never has to re-call Logic/Newton just to
    # answer a follow-up (see services/tutor_service.py).
    active_problem: SolveResponse | None = None
    active_notes: NoteContent | None = None
    # The current revision-quiz question, from the SAME verified question
    # bank the standalone Assessments & Revision feature uses (see
    # services/tutor_service.py's _resolve_revision_question) — unlike
    # active_problem/active_notes this can also change mid-conversation (the
    # student finishes one question and Ada moves to the next), so it's
    # echoed back on every turn rather than only on the turn that set it.
    active_question: RevisionQuestion | None = None
    revealed_step_index: int = 0


class TutorMessageResponse(BaseModel):
    speech: str
    whiteboard: list[WhiteboardBlock] = []
    revealed_step_index: int = 0
    mode: TutorMode
    awaiting_student: bool = False
    quick_replies: list[str] = []
    intent: str = "continue"

    # Only populated on the turn that actually called Logic/Newton, so the
    # frontend can cache it and send it back on every subsequent turn.
    active_problem: SolveResponse | None = None
    active_notes: NoteContent | None = None
    # Always reflects the current question (unchanged, freshly started, or
    # just advanced) — see the request field's docstring above for why this
    # one isn't gated to a single "creation" turn like the other two.
    active_question: RevisionQuestion | None = None


class TutorGreeting(BaseModel):
    speech: str
    quick_replies: list[str]


class TutorSpeechRequest(BaseModel):
    text: str
