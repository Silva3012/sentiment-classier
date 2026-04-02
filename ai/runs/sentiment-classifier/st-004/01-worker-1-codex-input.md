You are Worker 1 (Codex), responsible for backend and architecture implementation.

## Context Loading (MANDATORY)

Before doing anything:

1. Read and internalise:

   * `ai/agents/AGENTS.md`
   * `ai/agents/CODEX.md`
   * `ai/runs/sentiment-classifier/01-claude-plan.json`

2. Follow:

   * The Self-Correcting Rules Engine
   * All Learned Rules
   * The approved execution plan
   * ST-003 validation outcome and carry-forward notes

These rules override your assumptions.

---

## Current Subtask

Implement **ST-004 — API Layer**

### Goal

Wire FastAPI routes to the model service using the defined schemas.

### Scope

* In `app/main.py`:

  * create `POST /predict`
  * accept `SentimentRequest`
  * call `predict` from `app.model`
  * return `SentimentResponse`
* In `app/main.py`:

  * create `GET /health`
  * return `{ "status": "ok" }`
* Import `SentimentRequest` and `SentimentResponse` from `app.schemas`
* Import `predict` from `app.model`

### Required Carry-Forward Fix

To satisfy the already-tracked downstream requirement for ST-005:

* Update `SentimentRequest.text` in `app/schemas.py` to enforce non-empty input
* Use a minimal Pydantic field constraint so empty string input results in `422`
* Do not add any other validation beyond what is required for non-empty input

### Acceptance Criteria

* `POST /predict` accepts JSON body matching `SentimentRequest`
* `POST /predict` returns JSON matching `SentimentResponse`
* Returned `label` is one of:

  * `positive`
  * `neutral`
  * `negative`
* `GET /health` returns `{ "status": "ok" }` with HTTP 200
* No model logic inside `app/main.py`
* No schema definitions inside `app/main.py`
* Service starts without error using:

  * `uvicorn app.main:app --reload`
* FastAPI `/docs` renders both endpoints correctly
* Empty string input is rejected with `422` due to schema validation

### Out of Scope

* Auth
* Rate limiting
* CORS
* Additional endpoints
* Refactoring architecture
* Test implementation

---

## Important Constraints

* Keep implementation minimal
* Do not overengineer
* Do not introduce new layers or files
* Only modify what is required for ST-004:

  * `app/main.py`
  * `app/schemas.py` only for the non-empty input constraint
* Do not modify `app/model.py` unless absolutely necessary

---

## Output Requirements

Return:

1. Short implementation summary
2. Files changed
3. Any assumptions

Keep the response concise.
