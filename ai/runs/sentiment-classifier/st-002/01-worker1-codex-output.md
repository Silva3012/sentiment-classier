
Implementation summary: added the two minimal Pydantic schemas in app/schemas.py: SentimentRequest with text: str, and SentimentResponse with label: str and confidence: float, plus the requested inline docstring.

Files changed: app/schemas.py

Assumptions: I kept ST-002 strictly scoped to app/schemas.py only and did not add empty-string validation, enums, or any logic outside the schema definitions.