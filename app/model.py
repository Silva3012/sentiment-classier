from transformers import pipeline


MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"
NEUTRAL_THRESHOLD = 0.65
LABEL_MAP = {
    "POSITIVE": "positive",
    "NEGATIVE": "negative",
}

classifier = pipeline("sentiment-analysis", model=MODEL_NAME)


def predict(text: str) -> dict:
    result = classifier(text)[0]
    score = float(result["score"])

    # Neutral confidence is a heuristic derived from the threshold, not calibration.
    if score < NEUTRAL_THRESHOLD:
        return {
            "label": "neutral",
            "confidence": round(1.0 - score, 4),
        }

    return {
        "label": LABEL_MAP[result["label"]],
        "confidence": round(score, 4),
    }
