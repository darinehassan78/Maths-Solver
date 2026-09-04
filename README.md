# AI Maths Tutor

A full-stack app with two named agents sharing one curriculum/verification layer:

- **Logic** — the Maths Tutor. Solves questions step by step for IB Mathematics (AA/AI, SL/HL),
  GCSE/IGCSE, A-Level, Further Maths, AP Calculus and other secondary-school curricula, verifies
  its own working with both deterministic maths tools and an independent AI check, and grows a
  cited knowledge base by researching trusted educational sources on demand.
- **Newton** — the Maths Notes Creator. Generates colourful, verified revision notes for the same
  curricula, reusing Logic's curriculum data, provider setup, and verification tools rather than
  duplicating them. See [Newton (Maths Notes Creator)](#newton-maths-notes-creator) below.

## Architecture

```
frontend/   Next.js 14 (App Router) + TypeScript + Tailwind + KaTeX
backend/    FastAPI (Python) — agents, verification, knowledge base, API
```

### Request flow (backend/app/services/pipeline.py)

```
Student question (text and/or image)
  -> Vision agent extracts a structured problem from the image (if any)
  -> Classification: honour the student's chosen curriculum/topic, or
     classify automatically if "Other / Auto-detect"
  -> Knowledge retrieval: vector search over the knowledge base; if nothing
     relevant is found, the research agent runs a live, allow-listed web
     search, stores structured notes, and retrieval runs again
  -> Solver agent produces a full step-by-step solution (JSON) tailored to
     the chosen Teaching Mode and IB-style rigour
  -> Deterministic tool verification: SymPy/SciPy independently recompute
     whatever can be checked symbolically/numerically (derivatives,
     integrals, equation roots, domain restrictions, binomial/normal
     probabilities, regression, hypothesis tests)
  -> Independent AI verification: a second LLM call re-derives the answer
     from scratch (never shown the first solution's reasoning) and checks
     signs, arithmetic, algebra, units, domain, and whether the final
     answer actually answers the question
  -> If either verification stage fails, the solver is re-run with the
     identified issues and re-verified (bounded to
     MAX_VERIFICATION_REVISIONS retries)
  -> Student-friendly response returned, with citations to any knowledge
     used
```

This mirrors spec section 11: retrieval-augmented generation, not the model
"learning" from browsing — research results are persisted as structured,
citable notes and retrieved like any other knowledge base entry next time.

### Modularity

- **LLM provider**: `backend/app/providers/base.py` defines `LLMProvider`.
  `gemini_provider.py`, `anthropic_provider.py`, and `openai_provider.py`
  all implement it; `factory.py` selects one per `LLM_PROVIDER` env var
  (`gemini` | `anthropic` | `openai`), with independent model choices per
  agent role (solver/verifier/vision/research). Add a new provider by
  implementing the interface and registering it in the factory — nothing
  else in the codebase changes.
- **Embeddings**: same pattern in `providers/embeddings.py`
  (`EMBEDDINGS_PROVIDER=gemini|openai|voyage`).
- **Agents** (`backend/app/agents/`): each pedagogical role — solving,
  verifying, vision transcription, research, checking student work,
  generating similar questions — is its own module with its own prompt in
  `prompts.py`, so any one of them can be tuned or replaced independently.

## Project structure

```
backend/
  app/
    agents/          Logic's agents (solver, verifier, vision, research,
                      check-work, similar-question) + Newton's agents
                      (notes_agent, notes_verifier_agent) + all prompts
    api/routes/       FastAPI routers (solve, upload, research, meta,
                      health, notes)
    content/          Newton's static, hand-verified topic content
                      (one topic so far: completing_the_square.py)
    core/             curriculum/topic/command-term reference data
    db/               SQLAlchemy models + session + init script
    knowledge/        vector store, approved-source allow-list
    providers/        LLM provider + embedding provider abstractions
    schemas/          Pydantic request/response models (solve.py for
                      Logic, notes.py for Newton)
    services/         orchestration (pipeline, notes_service, plus one
                      service per Logic sub-agent)
    tools/            SymPy + SciPy/NumPy deterministic verification
                      tools, shared by both agents' verification passes
  tests/              pytest unit tests for both agents' correctness
frontend/
  src/
    app/              Next.js App Router — Logic's page at `/`, Newton's
                      at `/notes` and `/notes/[topic-slug]`
    components/       Logic's selectors/solution view; components/notes/
                      holds Newton's reusable sticky-note visual system
    lib/              typed API clients + shared TS types (notesApi.ts /
                      notesTypes.ts kept separate from Logic's own)
```

### Newton (Maths Notes Creator)

Newton turns one topic into colourful, teenager-facing revision notes — see
`app/schemas/notes.py` for the 15-section `NoteContent` shape (why it matters, key ideas,
formulas, a real plotted graph where relevant, a worked example, common mistakes, exam tips,
a memory trick, practice questions, and which curricula the topic applies to).

Like Logic, every draft goes through **generate → verify → revise**
(`app/services/notes_service.py`): a deterministic SymPy check independently re-derives the
worked example's algebra and (when present) the plotted graph's vertex/roots/y-intercept from
its own a/b/c, plus an independent second-AI check, before anything is marked `verified: true`.

Only one topic is currently approved and live: **Completing the Square**
(`app/content/completing_the_square.py`) — a static, hand-reviewed file rather than a live
generation call, so the sample stays guaranteed-correct regardless of model variance. Further
topics go through the same live `POST /api/notes/generate` pipeline, get reviewed, and are then
frozen into a new file the same way — each one needs explicit approval before being added to
`_AVAILABLE_TOPICS` in `app/api/routes/notes.py`.

## Installation

### Prerequisites

- Node.js 18.18+ and npm
- Python 3.11+
- A **free** Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)
  (default provider — no credit card required; covers solving, verification,
  vision/photo reading, and embeddings with one key)
- Nothing else required to run locally — the database defaults to a local
  SQLite file (see **Database setup**). Postgres is optional, only needed
  for a production/multi-instance deployment.

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate            # Windows
# source .venv/bin/activate       # macOS/Linux
pip install -r requirements.txt
copy .env.example .env            # Windows: copy, macOS/Linux: cp
# edit .env and set GEMINI_API_KEY (free, see Prerequisites)
python -m app.db.init_db          # creates local SQLite db + tables (or Postgres, if DATABASE_URL points there)
uvicorn app.main:app --reload --port 8000
```

Backend runs at `http://localhost:8000`; interactive API docs at
`http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm install
copy .env.example .env.local
# edit .env.local if the backend isn't at http://localhost:8000
npm run dev
```

Frontend runs at `http://localhost:3000`.

## Required API keys

Set these in `backend/.env` (never commit real keys — `.env` is gitignored):

| Variable | Required | Purpose |
|---|---|---|
| `GEMINI_API_KEY` | Yes (default provider — **free**, get one at [aistudio.google.com/apikey](https://aistudio.google.com/apikey), no card needed) | Solving, verification, vision, grounded research, and embeddings — one key covers the whole app |
| `ANTHROPIC_API_KEY` | Only if `LLM_PROVIDER=anthropic` | Alternative provider with the strongest allow-listed web search support |
| `OPENAI_API_KEY` | Only if `LLM_PROVIDER=openai` or `EMBEDDINGS_PROVIDER=openai` | Alternative text/vision provider or embeddings |
| `VOYAGE_API_KEY` | Only if `EMBEDDINGS_PROVIDER=voyage` | Alternative embeddings provider |

The provider is swappable purely via `LLM_PROVIDER` / `EMBEDDINGS_PROVIDER` in
`.env` — no code changes. See **Modularity** above.

## Database setup

**Default: zero setup.** `DATABASE_URL=sqlite:///./maths_tutor.db` (the
`.env.example` default) needs nothing installed — just run
`python -m app.db.init_db` once from `backend/` and it creates a local
SQLite file with `questions`, `solutions`, and `knowledge_chunks` (the
knowledge base — see `app/db/models.py`). Knowledge-base similarity search
runs in Python (cosine similarity over stored embeddings) rather than
requiring a vector-search database extension, which is what makes this
possible — see the docstring on `KnowledgeChunk.embedding`.

**For production / multi-instance deployments**, point `DATABASE_URL` at
Postgres instead (a local install, Docker, or a managed Supabase project)
and re-run `python -m app.db.init_db` — no code changes needed either way:

```bash
docker run -d --name maths-tutor-db -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:16
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/maths_tutor
```

(`pgvector` is *not* required even on Postgres, since similarity search is
Python-side — plain Postgres is enough. This trades some scalability for
zero infrastructure dependencies, which is the right call at the scale of
a curated tutoring knowledge base; see **Known limitations** below.)

## How the research system works

The research agent (`backend/app/agents/research_agent.py`) never scrapes
freely or "learns" permanently — it performs retrieval-augmented generation:

1. A question triggers a knowledge base similarity search
   (`app/knowledge/vector_store.py`, cosine similarity over pgvector).
2. If nothing relevant is found (or similarity is below
   `KNOWLEDGE_MIN_SIMILARITY`), the research agent runs a grounded web
   search against a trusted-source **allow-list**
   (`app/knowledge/sources.py`): IB, Cambridge International, Pearson
   Edexcel, AQA, OCR, Khan Academy, OpenStax, university OCW, reputable
   maths reference sites, calculator documentation, etc. — no paywalled
   question banks, textbook PDFs, or mark schemes.
   - With Anthropic as provider, the allow-list is passed straight to
     Claude's web search tool (`allowed_domains`), restricting search itself.
   - With Gemini (the default), Google Search grounding has no allow-list
     parameter — only `exclude_domains` — so restriction is enforced in
     code instead: every citation is checked against the allow-list before
     use (see `GeminiProvider.complete_with_web_search`).
3. The model is instructed to summarise findings **in its own words**
   (never verbatim reproduction, respecting copyright/ToS) as structured
   notes: topic, subtopic, curriculum, level, rule/method, worked
   explanation, source URL, source title, and a confidence score.
4. Every note's `source_url` is re-checked against the allow-list in code
   again (defense in depth, regardless of provider) before it's embedded
   and stored in `knowledge_chunks`.
5. Future questions retrieve from this stored knowledge base first — the
   live research step only re-runs when retrieval comes up thin.

Trigger research manually via `POST /api/research/ingest` (e.g. to
pre-populate the knowledge base), or browse what's stored via
`GET /api/research/knowledge?query=...`.

## Verification (spec section 6)

Every solution goes through two independent checks before reaching the
student (`app/agents/verification_agent.py`):

1. **Deterministic tools** (`app/tools/dispatch.py`,
   `app/tools/sympy_tools.py`, `app/tools/stats_tools.py`): a small LLM call
   extracts *only* the structured inputs a check needs (never the
   arithmetic itself); a fixed Python dispatcher then independently
   recomputes with SymPy/SciPy/NumPy — derivatives, integrals, equation
   roots (with back-substitution), domain restrictions, binomial/normal
   probabilities, linear regression, hypothesis-test p-values.
2. **Independent AI re-derivation**: a second LLM call solves the question
   from scratch without seeing the first solution's working, then compares.

If either stage finds a problem, the solver is re-run with the specific
issues and re-verified, up to `MAX_VERIFICATION_REVISIONS` times. The
student always sees whether a solution was verified/revised, and any
unresolved verification notes.

## Teaching modes

Selected per-request (`teaching_mode`): `teach_me`, `exam_solution`,
`hint`, `check_my_work`, `similar_question`. The first three share the
solve pipeline with mode-specific prompt addenda (`app/agents/prompts.py`);
`check_my_work` and `similar_question` use their own dedicated agents/routes.

## Running locally

1. `python -m app.db.init_db` once (from `backend/`) — creates the local
   SQLite database.
2. `uvicorn app.main:app --reload --port 8000` (from `backend/`).
3. `npm run dev` (from `frontend/`).
4. Open `http://localhost:3000`.

## Tests

```bash
cd backend
pytest
```

Covers the deterministic verification tools, including a guard test that
confirms the SymPy expression parser rejects code-injection attempts rather
than executing them (parsing is sandboxed to a fixed safe namespace — see
the module docstring in `app/tools/sympy_tools.py`).

## Deployment

- **Frontend**: Vercel (native Next.js support). Set
  `NEXT_PUBLIC_API_BASE_URL` to your deployed backend URL.
- **Backend**: any container host with outbound HTTPS (Render, Fly.io,
  Railway, AWS/GCP). Set all vars from `backend/.env.example` as environment
  variables/secrets — never bake keys into the image. Run
  `python -m app.db.init_db` once against the production database (or wire
  it into a release/migration step).
- **Database**: SQLite is fine for a single-instance deployment (mount a
  persistent volume for the `.db` file). For anything multi-instance or
  higher-traffic, switch `DATABASE_URL` to a managed Postgres — Supabase is
  the simplest option — and re-run `python -m app.db.init_db`.
- Configure `CORS_ORIGINS` on the backend to your deployed frontend origin.

## Known limitations of this first version

- The OpenAI provider does not implement grounded web search (the research
  agent needs `LLM_PROVIDER=gemini` or `anthropic`); it's a clean extension
  point in `openai_provider.py`.
- `google-generativeai` (the old Gemini SDK) is deprecated in favour of
  `google-genai`, which is what this codebase uses — but Google's Gemini API
  surface (especially search grounding) moves quickly; if `GeminiProvider`
  errors after a `pip install -U google-genai`, check
  `app/providers/gemini_provider.py` against the current
  [google-genai docs](https://ai.google.dev/gemini-api/docs).
- Switching `EMBEDDINGS_PROVIDER` changes the embedding vector size
  (Gemini 768, OpenAI 1536) — `EMBEDDING_DIM` and the database must be
  re-initialised (`python -m app.db.init_db`) together with the switch, or
  similarity scores will be meaningless (dimensions won't match).
- Knowledge-base similarity search is done in Python (cosine similarity
  over stored embeddings), not a database-native vector index — a
  deliberate trade-off for zero-infrastructure setup (see **Database
  setup**) that's fine at hundreds-to-low-thousands of knowledge notes but
  would need revisiting (e.g. pgvector + a SQL `ORDER BY` distance) at
  much larger scale.
- The research/RAG step (live web search grounding) fails gracefully by
  design — if it errors (quota, network, unsupported provider), the app
  logs a warning and answers the question without extra citations rather
  than failing the whole request. Solving/verification never depend on it
  succeeding. Confirmed in testing: on this free-tier key, the
  search-grounding tool returns `429 RESOURCE_EXHAUSTED` even when plain
  text/vision calls succeed — very likely because grounding specifically
  requires a billing-linked project even to use its free allowance. This
  is expected and handled; citations just won't appear until billing is
  linked (see the "Required API keys" table).
- **Free-tier daily quota is model-dependent — pick your default
  accordingly.** Flagship Gemini "-flash" models (e.g. `gemini-3.6-flash`)
  carry a very low free daily cap; we observed `20 requests/day` on a
  fresh key. One "Solve" click alone costs ~4 model calls (classify, solve,
  verify-extraction, verify — more if a revision loop triggers), so a
  flagship model's free quota exhausts in a handful of clicks. The default
  here is `gemini-flash-lite-latest`, whose free tier is high enough for
  normal use, at some cost to raw reasoning strength (partly offset by the
  verification pipeline). If you add billing, switch back to a flagship
  model via `GEMINI_*_MODEL` in `.env` for stronger reasoning on hard
  problems.
- Schema changes are applied via `python -m app.db.init_db`
  (`create_all`), not a migration tool — fine for a first version, but a
  real migration tool (e.g. Alembic) is worth adding before this evolves
  much further.
- No auth/multi-user accounts yet — `student_id` exists on `Question` for
  future use but nothing populates or enforces it.
- The frontend's Next.js build currently carries one unresolved
  moderate-severity advisory in a dependency Next.js itself bundles
  internally (`postcss`, dev-only source-map handling) that will be
  resolved by an eventual Next.js 15/16 upgrade — no other known
  vulnerabilities remain (see `npm audit`, `pip-audit`).
