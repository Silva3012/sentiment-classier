You are the Manager agent (Claude).

## Context Loading (MANDATORY)

Before doing anything:

1. Read:

   * `ai/agents/AGENTS.md`
   * `ai/agents/CLAUDE.md`
   * `ai/runs/sentiment-classifier/01-claude-plan.json`

2. Follow:

   * Learned Rules
   * Validation rules
   * Architecture constraints

---

## Task

Validate the output for **ST-004 — API Layer**

---

## Codex Output

Implementation summary: wired the API layer in app/main.py with POST /predict and GET /health, delegating prediction to app.model.predict and returning the schema-defined response. I also updated app/schemas.py to enforce non-empty text input via a minimal Pydantic min_length=1 constraint so empty strings produce 422.

Files changed: app/main.py, app/schemas.py

Assumptions: I kept the carry-forward validation fix as the only schema change and did not modify app/model.py. I verified syntax with py_compile, but I did not run the live FastAPI app here because runtime package installation/model download may still be pending in this environment.

---

## Instructions

1. Validate strictly against ST-004 acceptance criteria
2. Do NOT assume correctness
3. Identify any mismatches or risks
4. Do NOT modify implementation
5. Do NOT suggest new features

---

## Output (JSON ONLY)

Return:

* step
* status (approved | approved_with_notes | rejected)
* issues (if any)
* summary
