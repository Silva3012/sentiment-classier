# Sentiment Classifier v1

A fast, minimal sentiment classification API. It analyses text and classifies it as `positive`, `neutral`, or `negative`.

## Tech Stack
- **Python** (3.11+)
- **FastAPI**
- **Pydantic v2**
- **PyTorch**
- **HuggingFace Transformers** (Model: `distilbert-base-uncased-finetuned-sst-2-english`)

## Setup

1. Install module dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the local server using `uvicorn`:

```bash
uvicorn app.main:app --reload
```

*Note: The HuggingFace model may download to your local machine upon first run.*

The interactive API documentation is automatically accessible at `http://127.0.0.1:8000/docs`.

## Sentiment Label Contract

The API guarantees a normalised response schema including exactly one of these labels:

| Label      | Meaning |
| ---------- | ------- |
| `positive` | The text expresses a clear positive sentiment. |
| `neutral`  | The text expresses an ambiguous, mixed, or purely neutral sentiment. |
| `negative` | The text expresses a clear negative sentiment. |

The returned schema includes both `label` and `confidence`, where `confidence` is a floating point indicator ranging from `0.0` to `1.0`.

## API Usage Examples

### 1. Predict Sentiment
`POST /predict`

**Request:**
```bash
curl -X POST http://127.0.0.1:8000/predict \
     -H "Content-Type: application/json" \
     -d '{"text": "I absolutely loved this product."}'
```

**Response:**
```json
{
  "label": "positive",
  "confidence": 0.9998
}
```

### 2. Health Check
`GET /health`

**Request:**
```bash
curl -X GET http://127.0.0.1:8000/health
```

**Response:**
```json
{
  "status": "ok"
}
```

## Known Limitations & Architecture

* **Neutral Classification via Thresholding:** The pretrained base model (`distilbert-base-uncased...sst-2-english`) natively predicts only two classes: POSITIVE and NEGATIVE. To support a `neutral` classification, a rigorous thresholding strategy is statically applied in the model prediction layer. 
* **NEUTRAL_THRESHOLD:** We define an explicit `NEUTRAL_THRESHOLD` constant mapped to `0.65`.
* **Heuristic Confidence:** Any semantic prediction with a raw model confidence score strictly below `0.65` is re-labeled as `neutral`. To preserve valid outputs, the confidence mapping is inferred as `1.0 - max_score`. It's critical to note that the `neutral` confidence is a carefully tailored heuristic meant to satisfy API consistency, and not a statically calibrated model probability.
