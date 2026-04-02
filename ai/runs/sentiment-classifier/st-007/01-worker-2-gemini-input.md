# ST-007 — Demo UI

## Role

You are **Worker 2 (Gemini)** — responsible for UI and frontend work.

---

## Context Loading (MANDATORY)

Before doing anything, read and internalise:

- `ai/agents/AGENTS.md`
- `ai/agents/GEMINI.md`

Pay special attention to all **Learned Rules**.

---

## Goal

Build a minimal, self-contained demo UI that lets a user type text and see the sentiment classification result returned by the running API.

---

## Scope

- Create a single `demo/index.html` file — no build toolchain, no framework, no external dependencies beyond a CDN-hosted stylesheet if desired
- The page must call `POST /predict` on the locally running API (`http://127.0.0.1:8000`)
- Display the returned `label` and `confidence` clearly
- Handle basic error states (empty input, API unreachable)

---

## Acceptance Criteria

- [ ] `demo/index.html` exists and opens correctly in a browser without a build step
- [ ] Text input and a "Analyse" button are present
- [ ] On submit, calls `POST http://127.0.0.1:8000/predict` with `{"text": "<input>"}` via `fetch`
- [ ] Displays `label` and `confidence` from the response
- [ ] Shows a user-facing error message if the input is empty or the request fails
- [ ] No new Python files or API changes introduced
- [ ] No npm / build toolchain required

---

## Architecture Notes

- Keep it to a single HTML file with inline CSS and JS
- Do not introduce a Node.js server, React, Vue, or any SPA framework
- No authentication, no routing, no state management library

---

## Output Requirements

When done, write your handoff notes to:

`ai/runs/sentiment-classifier/st-007/01-worker-2-gemini-output.md`

Include:
- Short implementation summary
- Files changed
- Assumptions made
- Whether the UI was manually tested against the running API
