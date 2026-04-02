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
   * ST-004 validation outcome

These rules override your assumptions.

---

## Current Subtask

Implement **ST-005 — Integration Smoke Tests**

### Goal

Write a minimal smoke test suite that verifies the end-to-end API contract.

### Scope

* Create `tests/test_api.py`
* Use `pytest` and FastAPI `TestClient`
* Implement these tests:

1. **Positive input**

   * `POST /predict`
   * assert status `200`
   * assert response contains:

     * `label` in `["positive", "neutral", "negative"]`
     * `confidence` as float in `[0.0, 1.0]`

2. **Negative input**

   * `POST /predict`
   * assert status `200`
   * assert response contains:

     * `label` in `["positive", "neutral", "negative"]`
     * `confidence` as float in `[0.0, 1.0]`

3. **Ambiguous / neutral-style input**

   * `POST /predict`
   * assert status `200`
   * assert response contains:

     * `label` in `["positive", "neutral", "negative"]`
     * `confidence` as float in `[0.0, 1.0]`

4. **Health check**

   * `GET /health`
   * assert status `200`
   * assert body equals:

     * `{ "status": "ok" }`

5. **Empty string validation**

   * `POST /predict` with empty string
   * assert status `422`

### Acceptance Criteria

* All five tests pass with:

  * `pytest tests/test_api.py`
* Tests use FastAPI `TestClient`
* Tests do not mock `predict()`
* Tests validate response schema shape:

  * `label` is `str`
  * `confidence` is `float`
* No unnecessary helpers, fixtures, or config files
* Test file remains minimal and standalone

### Out of Scope

* Unit tests for model internals
* Mocking
* Coverage reporting
* Load tests
* CI pipeline work

---

## Important Constraints

* Keep tests minimal and focused
* Do not overengineer
* Do not add `conftest.py`
* Do not add fixtures unless absolutely necessary
* Do not modify production code unless a test reveals a genuine contract mismatch that blocks ST-005 completion

---

## Output Requirements

Return:

1. Short implementation summary
2. Files changed
3. Any assumptions
4. Whether tests passed locally

Keep the response concise.
