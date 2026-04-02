# ST-005 — Validation Notes

## Validation Result

**Status:** Approved
**Validator:** Claude (Manager)
**Validation method:** Tests executed live — `pytest tests/test_api.py -v`

---

## Acceptance Criteria Outcome

| Criterion | Result |
|---|---|
| All five tests pass: pytest tests/test_api.py | PASS |
| Tests use FastAPI TestClient — no live server required | PASS |
| Tests do not mock predict() — they call the real model | PASS |
| Response schema validated in each test: label is str, confidence is float | PASS |
| No test helpers, fixtures, or conftest.py beyond what is strictly necessary | PASS |
| No test framework config files required to run | PASS |

---

## Live Test Run

```
platform darwin -- Python 3.13.9, pytest-8.4.2
rootdir: /Users/ntsikasilvano/Desktop/development/sentiment-classifier

tests/test_api.py::test_predict_positive_input       PASSED  [ 20%]
tests/test_api.py::test_predict_negative_input       PASSED  [ 40%]
tests/test_api.py::test_predict_ambiguous_input      PASSED  [ 60%]
tests/test_api.py::test_health_check                 PASSED  [ 80%]
tests/test_api.py::test_predict_empty_string_validation PASSED [100%]

5 passed, 1 warning in 9.13s
```

---

## Implementation Summary

`tests/test_api.py` is minimal and correctly structured:

- `client = TestClient(app)` — module-level client, no live server
- 5 test functions covering all plan-defined scenarios
- `assert_prediction_response()` — inline helper, used 3 times, checks label type, label value, confidence type and range
- `sys.path.insert(0, ...)` — avoids conftest.py or pytest config for import resolution

### Test coverage

| Test | Input | Expected | Assertion |
|---|---|---|---|
| test_predict_positive_input | "I absolutely loved this product." | 200 + valid contract | assert_prediction_response |
| test_predict_negative_input | "This was a terrible experience." | 200 + valid contract | assert_prediction_response |
| test_predict_ambiguous_input | "It was fine, I guess." | 200 + valid contract | assert_prediction_response |
| test_health_check | GET /health | 200 + {"status": "ok"} | exact match |
| test_predict_empty_string_validation | {"text": ""} | 422 | status code only |

---

## Notes

### 1. Deprecation warning (non-blocking)

One warning from transformers internals:
```
DeprecationWarning: Deprecated in 0.9.0: WordPiece.__init__ will not create from files anymore
```
Library internals — no action required for v1.

### 2. sys.path.insert workaround

- Line 6: `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))`
- Avoids conftest.py or pytest.ini for import resolution
- Works correctly when run from repo root: `pytest tests/test_api.py`
- Acceptable for v1

---

## Next Step

Proceed to:
**ST-006 — Documentation and API Reference**

> Assign to: Gemini (Worker - UI/Docs)
