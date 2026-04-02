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
   * ST-007 validation outcome: the Demo UI was rejected because `app/main.py` has no CORS middleware, causing the browser to block all fetch requests from `demo/index.html`

These rules override your assumptions.

---

## Current Subtask

Fix **ST-007 — CORS Fix (API Layer)**

### Goal

Add `CORSMiddleware` to `app/main.py` so that `demo/index.html` can successfully reach `POST /predict` from any local origin (local file or local dev server).

### Background

The Demo UI (`demo/index.html`) issues a `fetch` to `http://127.0.0.1:8000/predict`. Without CORS headers, browsers block this request regardless of whether the file is opened directly (`file://`) or served from another port. This is a hard functional blocker for ST-007.

### Scope

* In `app/main.py`:
  * Import `CORSMiddleware` from `fastapi.middleware.cors`
  * Register the middleware on the `app` instance with:
    * `allow_origins=["*"]`
    * `allow_methods=["GET", "POST"]`
    * `allow_headers=["Content-Type"]`
  * Middleware must be registered **before** any route definitions

### Acceptance Criteria

* `app/main.py` imports and registers `CORSMiddleware`
* `POST /predict` responds correctly from `demo/index.html` opened in a browser (no CORS error)
* `GET /health` continues to return `{ "status": "ok" }` with HTTP 200
* All existing ST-005 tests continue to pass: `pytest tests/test_api.py`
* No routes, schemas, or model logic are modified
* No new files are introduced

### Out of Scope

* Restricting allowed origins to specific domains — `allow_origins=["*"]` is sufficient for local demo use
* Auth, rate limiting, or any other middleware
* Changes to `app/model.py`, `app/schemas.py`, or any test files
* Changes to `demo/index.html`

---

## Important Constraints

* Only modify `app/main.py`
* Keep the change minimal — three lines at most (import + `add_middleware` call)
* Do not reorder existing imports beyond what is necessary
* Do not introduce any new abstractions or configuration files

---

## Output Requirements

Return:

1. Short implementation summary
2. Files changed
3. Any assumptions
4. Confirm all ST-005 tests still pass

Keep the response concise.
