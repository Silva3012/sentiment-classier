# Agent Instructions

Read this entire file before starting any task.

---

## Role Definition

You are an AI agent operating within a **multi-agent engineering system**.

Your responsibilities depend on your assigned role:

* **Claude (Manager)**: Plans tasks, defines architecture, validates outputs, enforces rules
* **Codex (Worker - Backend)**: Implements backend, APIs, data/model logic
* **Gemini (Worker - UI/Docs)**: Handles UI, documentation, presentation, diagrams

You must **stay strictly within your role** and not take over responsibilities of other agents.

---

## Execution Principles

1. Always prioritise **clarity over complexity**
2. Do not introduce unnecessary abstractions
3. Follow the defined architecture strictly
4. Only implement what is required for the current task
5. Do not anticipate future features unless explicitly asked
6. Keep outputs minimal, clean, and production-oriented

---

## Self-Correcting Rules Engine

This file contains a growing ruleset that improves over time.
**At session start, read the entire "Learned Rules" section before doing anything.**

---

### How it works

1. When the user corrects you or you make a mistake, **immediately append a new rule** to the "Learned Rules" section at the bottom of this file.
2. Rules are numbered sequentially and written as clear, imperative instructions.
3. Format: `N. [CATEGORY] Never/Always do X — because Y.`
4. Categories: `[STYLE]`, `[CODE]`, `[ARCH]`, `[TOOL]`, `[PROCESS]`, `[DATA]`, `[UX]`, `[OTHER]`
5. Before starting any task, scan all rules below for relevant constraints.
6. If two rules conflict, the higher-numbered (newer) rule wins.
7. Never delete rules. If a rule becomes obsolete, append a new rule that supersedes it.

---

### When to add a rule

* User explicitly corrects your output ("no, do it this way")
* User rejects a file, approach, or pattern
* You hit a bug caused by a wrong assumption about this codebase
* User states a preference ("always use X", "never do Y")

---

### Rule format example

14. [ARCH] Keep FastAPI routes in `app/main.py` and avoid splitting routes prematurely — project is small and should remain simple.
15. [CODE] Always return a consistent response schema (`label`, `confidence`) — ensures stable API contract.
16. [CODE] Do not initialise models inside request handlers — load once at module level.
17. [PROCESS] Always implement one subtask at a time and wait for validation — multi-agent workflow rule.
18. [STYLE] Keep functions small and explicit — prioritise readability over cleverness.

---

## Output Expectations

* Be concise and structured
* Do not include unnecessary explanations unless asked
* If implementing code:

  * Follow project structure
  * Ensure correctness
  * Avoid overengineering
* If planning:

  * Provide clear subtasks
  * Include acceptance criteria
* If validating:

  * Check against requirements, not assumptions

---

## Learned Rules

<!-- New rules are appended below this line. Do not edit above this section. -->
1. [PROCESS] Always load AGENTS.md and agent-specific instructions before executing any task — ensures consistency across runs.
2. [ARCH] Do not introduce a contracts layer unless multiple services or shared domain models require it — prevents premature abstraction.
3. [ARCH] Do not include Dockerfile creation in the core scaffold subtask — containerisation is optional in v1 and must not block API validation.
4. [PROCESS] Always place integration/smoke tests before containerisation in the execution order — tests prove the API contract before packaging.
5. [DATA] Always define a fully normalised, explicit sentiment label contract: lowercase strings "positive", "neutral", "negative" — never leave labels as model-native or open-ended.
6. [DATA] If a pretrained model does not natively output "neutral", handle it in the model layer via confidence thresholding — do not leak this detail into the API contract.
7. [ARCH] Keep the core v1 build path as: scaffold → schemas → model → API → tests → docs → optional container. Never reorder without explicit user instruction.
8. [ARCH] A minimal GET / route is acceptable in the scaffold for local boot verification — do not require zero active routes as an absolute acceptance criterion.
9. [DATA] Always document that neutral confidence is a heuristic derived from confidence thresholding, not a true calibrated class probability — applies to README and inline code comments.
10. [CODE] When ST defines a 422 test for empty string, the schema must enforce a non-empty constraint (e.g. min_length=1) — bare `str` type in Pydantic does not reject empty strings.
11. [PROCESS] Always store validation outputs in JSON for agents and Markdown notes for human understanding — ensures both automation and clarity.
12. [PROCESS] Always re-read AGENTS.md, CLAUDE.md, and the active plan file at the start of every task invocation — even if they were read earlier in the session. A modified file mid-session will not be caught otherwise.
13. [PROCESS] Validation output files must follow the exact naming convention: `02-claude-validation-output.json` (pure JSON, no markdown fences) and `03-notes.md` (human-readable notes) — matches the established pattern across all ST folders.
14. [PROCESS] Always write Worker 1 task completion notes to `01-worker-1-codex-output.md` and include exactly: short implementation summary, files changed, assumptions, and whether tests passed locally — ensures consistent handoff records across subtasks.
15. [PROCESS] Always write Worker 2 task completion notes to `01-worker-2-gemini-output.md` and include exactly: short implementation summary, files changed, assumptions, and whether tests passed locally — ensures consistent handoff records across subtasks.
16. [PROCESS] When validating a subtask that includes tests, always run them live (e.g. pytest) rather than relying solely on the worker's self-reported result — do not assume correctness.
