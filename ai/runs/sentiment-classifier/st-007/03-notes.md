# ST-007 — Manager Notes

## Validation Result: APPROVED (re-run)

---

## What Happened

ST-007 was initially **rejected** on first validation. The Demo UI (`demo/index.html`) was well-built but could not function because `app/main.py` had no CORS middleware. The browser blocked every `fetch` to `http://127.0.0.1:8000/predict` due to cross-origin policy — meaning the UI's core purpose (displaying predictions) was never reachable.

Gemini (Worker 2) acknowledged the CORS risk in the output notes but classified it as out of scope because ST-007 acceptance criteria stated "no API changes". The Manager overrode this classification: adding middleware is a runtime configuration change, not an API contract change, and a demo that cannot reach the API is not a passing deliverable.

---

## Fix Applied

Codex (Worker 1) added `CORSMiddleware` to `app/main.py`:

- Import: `from fastapi.middleware.cors import CORSMiddleware`
- Registration: `app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET", "POST"], allow_headers=["Content-Type"])`
- Registered **before** route definitions — correct order
- Only `app/main.py` was modified — no schema, model, or test changes

---

## Regression Check

All 5 ST-005 smoke tests passed after the CORS fix:

```
pytest tests/test_api.py -v
5 passed, 0 failed
```

One pre-existing deprecation warning from the HuggingFace tokenizer — not introduced by this change.

---

## Carry-Forward Notes for ST-008

- `app/main.py` now includes `CORSMiddleware` — the Dockerfile must not override or strip this
- No other API, schema, or model changes were made in ST-007
- `demo/index.html` is at `demo/index.html` — the Dockerfile does not need to serve it, but the path should be noted for any future container serving setup

---

## Proposed Rule Addition (AGENTS.md)

> **Rule 17** — [ARCH] When a Demo UI subtask is planned, always ensure CORSMiddleware is configured in the API layer before or alongside it — a UI that cannot reach the API due to CORS is not a passing deliverable regardless of how gracefully it handles the error.
