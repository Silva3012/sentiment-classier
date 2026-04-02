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
   * ST-002 validation outcome

These rules override your assumptions.

---

## Current Subtask

Implement **ST-003 — Model Service**

### Goal

Implement sentiment prediction logic with normalised three-label output.

### Scope

* In `app/model.py`, load `distilbert-base-uncased-finetuned-sst-2-english` using `transformers.pipeline` at module level
* Define `NEUTRAL_THRESHOLD = 0.65` as a module-level constant
* Implement `predict(text: str) -> dict`
* In `predict()`:

  * run inference
  * if max score < `NEUTRAL_THRESHOLD`, return:

    * `label: "neutral"`
    * `confidence: round(1.0 - max_score, 4)`
  * otherwise map:

    * `POSITIVE -> "positive"`
    * `NEGATIVE -> "negative"`
    * return `confidence: round(score, 4)`
* Keep all logic inside `app/model.py`

### Acceptance Criteria

* Model pipeline is loaded at module level, not inside `predict()`
* `NEUTRAL_THRESHOLD` exists as a named module-level constant
* `predict()` accepts a single `str` argument
* `predict()` returns exactly:

  * `label: str`
  * `confidence: float`
* `label` is always one of:

  * `positive`
  * `neutral`
  * `negative`
* `confidence` is always between `0.0` and `1.0`
* No FastAPI imports or HTTP concerns in `app/model.py`
* `predict()` is callable and returns correct types on valid input without error

### Out of Scope

* Batching
* Fine-tuning
* Multiple models
* Caching
* API wiring
* Validation changes in `schemas.py`

---

## Important Notes

* Keep this subtask strictly focused on `app/model.py`
* Do not modify `app/main.py` or `app/schemas.py`
* Do not add API logic
* Do not overengineer
* Neutral confidence is a heuristic; do not attempt calibration

---

## Output Requirements

Return:

1. Short implementation summary
2. Files changed
3. Any assumptions

Keep the response concise.
