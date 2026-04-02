Implementation summary: added the ST-003 model service in app/model.py with a module-level transformers.pipeline, NEUTRAL_THRESHOLD = 0.65, and a minimal predict(text: str) -> dict that returns normalized positive, neutral, or negative labels with rounded float confidence.

Files changed: app/model.py

Assumptions: I kept the change strictly inside app/model.py and used the model’s native POSITIVE/NEGATIVE outputs as the only non-neutral cases. I verified syntax with py_compile, but I did not run live inference here because that depends on installed packages and first-run model download availability.