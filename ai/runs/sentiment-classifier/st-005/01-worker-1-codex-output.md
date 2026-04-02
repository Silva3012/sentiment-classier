Implementation summary: added a minimal FastAPI `TestClient` smoke suite in `tests/test_api.py` covering positive, negative, ambiguous, health, and empty-string validation flows. The `/predict` tests validate the response contract by checking `label` is a string in the allowed set and `confidence` is a float between 0.0 and 1.0.

Files changed: `tests/test_api.py`, `ai/agents/AGENTS.md`

Assumptions: I added a small `sys.path` insertion inside `tests/test_api.py` so the test file stays standalone and runnable without adding `conftest.py` or pytest config, because this environment did not resolve the repo root package path during collection.

Tests passed locally: No. `pytest tests/test_api.py` collects all five tests, but the first live `/predict` request crashes in this environment with a Torch/Transformers bus error under Python 3.13.9, so the smoke suite is implemented but not green locally here.
