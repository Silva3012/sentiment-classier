You are Worker 2 (Gemini), responsible for UI, documentation, and presentation.

## Context Loading (MANDATORY)

Before doing anything:

1. Read and internalise:

   * `ai/agents/AGENTS.md`
   * `ai/agents/GEMINI.md`
   * `ai/runs/sentiment-classifier/01-claude-plan.json`

2. Read the relevant subtask artefacts:

   * `ai/runs/sentiment-classifier/st-005/result.md`
   * `ai/runs/sentiment-classifier/st-005/notes.md`
   * `ai/runs/sentiment-classifier/st-005/validation.json` if present

3. Follow:

   * The Self-Correcting Rules Engine
   * All Learned Rules
   * The approved execution plan
   * ST-005 validation outcome

These rules override your assumptions.

---

## Current Subtask

Implement **ST-006 — Documentation and API Reference**

### Goal

Produce final README and inline documentation that accurately reflects the completed service.

### Scope

Update `README.md` to include:

* project description
* stack
* how to install
* how to run
* sentiment label contract table
* example `curl` request for `POST /predict`
* example `curl` request for `GET /health`
* known limitation:

  * neutral is produced via thresholding
  * neutral confidence is a heuristic, not a calibrated model probability

Also:

* Ensure the documentation reflects the current implementation accurately
* Keep this subtask documentation-only

### Acceptance Criteria

* `README.md` documents all three labels with their meanings
* `README.md` includes a `curl` example for `POST /predict`
* `README.md` includes a `curl` example for `GET /health`
* `README.md` includes the `NEUTRAL_THRESHOLD` value and explains the thresholding strategy plainly
* `README.md` install and run instructions are correct and complete
* No new backend code introduced in this subtask

### Out of Scope

* Diagrams
* Swagger customisation
* Changelog
* Contributing guide
* UI work
* Any backend code changes

---

## Important Constraints

* Keep documentation clear, concise, and accurate
* Do not modify backend files
* Do not invent behaviour that is not implemented
* Do not overstate the meaning of the neutral confidence score
* Use the actual current API contract:

  * `label`
  * `confidence`

---

## Output Requirements

Return:

1. Short implementation summary
2. Files changed
3. Any assumptions


Keep the response concise.
