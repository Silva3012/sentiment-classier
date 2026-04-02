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
   * Your role and architecture constraints

These rules override your assumptions.

---

## Current Subtask

Implement **ST-001 — Scaffold Validation and Alignment**

### Goal

Validate and align the existing manually initialised scaffold to match the defined architecture exactly.

### Scope

* Create `app/__init__.py` (empty)
* Delete `app/utils.py` if it exists
* Keep `app/main.py` minimal and aligned with the architecture
* Confirm `app/model.py` and `app/schemas.py` exist (empty stubs are acceptable)
* Write minimal `README.md`:

  * one-line project description
  * `pip install -r requirements.txt`
  * `uvicorn app.main:app --reload`
  * note that the HuggingFace model may download on first run
* Ensure `requirements.txt` contains pinned dependencies for:

  * `fastapi`
  * `uvicorn`
  * `transformers`
  * `torch`
  * `pydantic`

### Acceptance Criteria

* `app/__init__.py` exists
* `app/utils.py` does not exist
* `app/main.py` is minimal and boots cleanly
* `app/model.py` exists
* `app/schemas.py` exists
* `requirements.txt` is present with pinned required dependencies
* `README.md` contains project description and uvicorn run command
* No extra files in `app/` beyond:

  * `__init__.py`
  * `main.py`
  * `model.py`
  * `schemas.py`

### Out of Scope

* Implementation logic
* Dockerfile
* Tests
* CI/CD

---

## Important Notes

* The project was manually initialised already
* Do not overengineer
* Do not introduce new layers or directories
* A minimal root route is acceptable only if needed to verify local boot, but keep `app/main.py` extremely small
* Do not implement prediction logic yet
* Do not add validation logic yet

---

## Output Requirements

Return:

1. A short implementation summary
2. Files changed
3. Any assumptions

Keep the response concise.

*********************************************************************************

*********************************************************************************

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
   * Claude's ST-001 validation notes

These rules override your assumptions.

---

## Task

Resolve the remaining **ST-001 housekeeping issues** identified by Claude before ST-002 begins.

### Required Actions

1. Delete:

   * `app/__pycache__/`
   * any `*.pyc` files under `app/`
   * `app/.DS_Store` if present
   * any root `.DS_Store` if present

2. Update `.gitignore` to include at minimum:

   * `__pycache__/`
   * `*.pyc`
   * `.DS_Store`
   * `.venv/`

### Constraints

* Do not modify implementation files beyond what is needed for cleanup
* Do not begin ST-002
* Do not add new features
* Do not change architecture
* Keep this strictly as repo hygiene / scaffold alignment

---

## Output Requirements

Return:

1. Short summary of cleanup completed
2. Files changed
3. Any assumptions

Keep the response concise.
