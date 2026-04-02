from fastapi import FastAPI

from app.model import predict
from app.schemas import SentimentRequest, SentimentResponse

app = FastAPI()


@app.post("/predict", response_model=SentimentResponse)
def predict_sentiment(request: SentimentRequest) -> SentimentResponse:
    return SentimentResponse(**predict(request.text))


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
