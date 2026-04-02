Implementation summary: wired the API layer in app/main.py with POST /predict and GET /health, delegating prediction to app.model.predict and returning the schema-defined response. I also updated app/schemas.py to enforce non-empty text input via a minimal Pydantic min_length=1 constraint so empty strings produce 422.

Files changed: app/main.py, app/schemas.py

Assumptions: I kept the carry-forward validation fix as the only schema change and did not modify app/model.py. I verified syntax with py_compile, but I did not run the live FastAPI app here because runtime package installation/model download may still be pending in this environment.