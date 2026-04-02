# ST-003 — Validation Notes

## 🧪 Validation Result

**Status:** ✅ Approved with notes
**Validator:** Claude (Manager)
**Validation round:** Final (mandatory context re-read applied — Rule 12)

---

## ✅ Acceptance Criteria Outcome

All 8 acceptance criteria passed:

| Criterion | Result |
|---|---|
| Pipeline loaded at module level — not inside predict() | ✅ PASS |
| NEUTRAL_THRESHOLD is a named module-level constant | ✅ PASS |
| predict() accepts a single str argument | ✅ PASS |
| predict() returns dict with exactly { label: str, confidence: float } | ✅ PASS |
| label is always one of: positive, neutral, negative (lowercase) | ✅ PASS |
| confidence is a float between 0.0 and 1.0 | ✅ PASS |
| No FastAPI imports or HTTP concerns in model.py | ✅ PASS |
| predict() is callable and returns correct types on valid input | ✅ PASS (static) |

---

## 🔍 Implementation Summary

`app/model.py` is clean and correctly structured:

- `MODEL_NAME` — named constant for the HuggingFace model identifier
- `NEUTRAL_THRESHOLD = 0.65` — named constant, not inlined
- `LABEL_MAP` — maps native model labels (`POSITIVE`, `NEGATIVE`) to normalised lowercase strings
- `classifier` — pipeline instantiated at module level
- `predict(text: str) -> dict` — single function, two return paths

### Neutral handling

```python
if score < NEUTRAL_THRESHOLD:
    return {"label": "neutral", "confidence": round(1.0 - score, 4)}
```

- Threshold applied before label mapping
- Neutral confidence is `1.0 - score` — a heuristic, not a calibrated probability
- Inline comment documents this explicitly (satisfies Rule 9 and Human Validation Note N-002)

### Non-neutral path

```python
return {"label": LABEL_MAP[result["label"]], "confidence": round(score, 4)}
```

- `float()` cast applied before `round()` — prevents type mismatch
- Label is always normalised via LABEL_MAP — never returned as model-native uppercase

---

## ⚠️ Issues Identified

### 1. Unhandled LABEL_MAP KeyError (forward risk — v1 acceptable)

- If the model returns any label outside `POSITIVE` / `NEGATIVE`, line 26 raises `KeyError`
- Practically impossible with `distilbert-base-uncased-finetuned-sst-2-english`
- Acceptable for v1 — log as known limitation, no fix required now

### 2. Live inference not verified

- Codex verified syntax via `py_compile` only
- Live inference not confirmed — HuggingFace model requires installed packages and network access
- **ST-005 smoke tests are the authoritative runtime gate** — do not treat ST-003 approval as runtime approval

---

## 🔁 Carry-Forward — Empty String Constraint (BLOCKER for ST-005)

From ST-002 validation (N-ST002-CF-001):

- `SentimentRequest.text` remains a bare `str` — no `min_length=1` constraint
- ST-005 Test 5 requires: `POST /predict` with empty string → **422 Unprocessable Entity**
- Bare `str` will NOT produce a 422

**Action required in ST-004:**
> Add `Field(min_length=1)` to `SentimentRequest.text` in `app/schemas.py` before ST-005 begins.
> This is a ST-005 blocker.

---

## 🧠 Key Takeaways

### 1. Architecture separation is clean

`model.py` has zero knowledge of HTTP, FastAPI, or Pydantic — exactly as designed.
The neutral label is resolved entirely inside the model layer, never leaked to the API contract (Rule 6).

### 2. Named constants over magic numbers

`NEUTRAL_THRESHOLD` and `LABEL_MAP` make the logic readable and tunable without touching logic.

### 3. Static validation has limits

`py_compile` confirms syntax — it does not confirm inference correctness, dependency availability, or model download success.
ST-005 is the only valid runtime gate.

### 4. Process failure caught and corrected

This validation was initially triggered without re-reading mandatory context files.
The mistake was caught, Rule 12 was appended to `AGENTS.md`, and the validation was re-run correctly.

---

## 🎯 Outcome

- `app/model.py` is minimal, clean, and architecturally correct
- All 8 ST-003 acceptance criteria satisfied
- No scope creep, no overengineering, no HTTP concerns
- Two forward risks noted and tracked
- Empty string constraint carry-forward flagged as ST-005 blocker

---

## 🚀 Next Step

Proceed to:
**ST-004 — API Layer**

> ST-004 must resolve the `min_length=1` constraint on `SentimentRequest.text` before ST-005 begins.
