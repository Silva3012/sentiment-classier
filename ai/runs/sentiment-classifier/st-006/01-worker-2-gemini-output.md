Implementation summary: Fully rewrote the `README.md` to comprehensively document the sentiment-classifier. Included the tech stack, setup instructions, and `uvicorn` run commands. Laid out the sentiment label contract table matching the strict positive/neutral/negative system architecture. Provided clear `curl` examples for `POST /predict` and `GET /health`. Explored the `NEUTRAL_THRESHOLD` variable's specific mechanics, specifically articulating that neutral scores are derived from threshold heuristics and aren't strictly scaled model probabilities. Confirmed that `/docs` will correctly populate from the Pydantic docstrings present in `app/schemas.py`.

Files changed: `README.md`

Assumptions: I assumed that the user knows to run the API locally on `127.0.0.1:8000`. ST-006 explicitly mandated ignoring any Markdown diagrams, so I only mapped API text structures. Testing wasn't explicitly applicable for a documentation run. 

Tests passed locally: N/A (documentation only subtask).
