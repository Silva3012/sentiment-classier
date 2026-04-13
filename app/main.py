from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.model import predict
from app.schemas import SentimentRequest, SentimentResponse

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


@app.post("/predict", response_model=SentimentResponse)
def predict_sentiment(request: SentimentRequest) -> SentimentResponse:
    return SentimentResponse(**predict(request.text))


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
