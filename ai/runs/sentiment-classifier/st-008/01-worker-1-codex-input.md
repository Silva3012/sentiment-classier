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
   * ST-007 carry-forward notes: `ai/runs/sentiment-classifier/st-007/03-notes.md`

These rules override your assumptions.

---

## Current Subtask

Implement **ST-008 — Containerisation**

### Goal

Package the validated service in a minimal Docker container so it can be built and run without a local Python environment.

### Scope

* Write a `Dockerfile` in the project root using `python:3.11-slim` as the base image
* `COPY requirements.txt` and install dependencies via `pip install --no-cache-dir -r requirements.txt`
* `COPY app/` directory into the image
* `EXPOSE 8000`
* `CMD` must start the service with: `uvicorn app.main:app --host 0.0.0.0 --port 8000`

### Acceptance Criteria

* `docker build -t sentiment-classifier .` completes without error
* `docker run -p 8000:8000 sentiment-classifier` starts the service
* `POST /predict` returns a correct `{ label, confidence }` response from `localhost:8000`
* `GET /health` returns `{ "status": "ok" }` from within the container
* Image uses `python:3.11-slim` — no unnecessary tools installed
* `CORSMiddleware` is preserved — `app/main.py` is copied as-is, no stripping of middleware
* No `docker-compose`, no multi-stage build

### Out of Scope

* `docker-compose`
* Multi-stage builds
* CI/CD or image publishing
* Serving `demo/index.html` from within the container
* Any changes to `app/`, `tests/`, `demo/`, or `requirements.txt`

---

## Important Constraints

* Only introduce one new file: `Dockerfile` in the project root
* Do not modify any existing files
* Do not add a `.dockerignore` unless it is strictly necessary — if added, it must not exclude `app/` or `requirements.txt`
* Keep the Dockerfile minimal — no unnecessary layers or instructions

---

## Output Requirements

Return:

1. Short implementation summary
2. Files changed
3. Any assumptions
4. Confirm the `docker build` and `docker run` commands completed successfully

Keep the response concise.
