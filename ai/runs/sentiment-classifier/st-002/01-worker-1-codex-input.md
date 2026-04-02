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
   * ST-001 final validation outcome

These rules override your assumptions.

---

## Current Subtask

Implement **ST-002 — Schema Definitions**

---

## Goal

Define Pydantic schemas that establish the stable, normalised API contract.

---

## Scope

* Implement `SentimentRequest` in `app/schemas.py`

  * exactly:

    * `text: str`

* Implement `SentimentResponse` in `app/schemas.py`

  * exactly:

    * `label: str`
    * `confidence: float`

* Add a short inline docstring on `SentimentResponse` stating:

  * `label` is one of: `positive`, `neutral`, `negative`
  * `confidence` is between `0.0` and `1.0`

---

## Acceptance Criteria

* `SentimentRequest` has exactly one field: `text` (type: str)
* `SentimentResponse` has exactly two fields:

  * `label` (str)
  * `confidence` (float)
* No extra or optional fields
* Schemas are importable without error
* No model logic in `app/schemas.py`
* No API logic in `app/schemas.py`
* No imports beyond Pydantic in `app/schemas.py`

---

## Out of Scope

* Validators beyond Pydantic defaults
* Empty-string validation
* Enums or Literal types
* Any logic outside `app/schemas.py`

---

## Important Constraints

* Keep this subtask minimal and focused
* Do NOT modify files outside `app/schemas.py`
* Do NOT introduce additional abstractions
* Do NOT anticipate future requirements

---

## Output Requirements

Return:

1. Short implementation summary
2. Files changed
3. Any assumptions

Keep the response concise.
