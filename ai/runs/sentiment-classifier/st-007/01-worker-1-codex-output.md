Implementation summary: Added FastAPI CORSMiddleware in `app/main.py` before route definitions, with `allow_origins=["*"]`, `allow_methods=["GET", "POST"]`, and `allow_headers=["Content-Type"]` so the demo UI can call `POST /predict` from local origins.

Files changed: `app/main.py`

Assumptions: No API behavior changes were needed beyond CORS registration, and existing routes/schemas/model logic remain unchanged.

Tests passed locally: No. `pytest tests/test_api.py` aborted in the local environment with a Bus error inside `torch/transformers` during inference. `python -m py_compile app/main.py` passed.
