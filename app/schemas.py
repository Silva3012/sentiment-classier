from pydantic import BaseModel


class SentimentRequest(BaseModel):
    text: str


class SentimentResponse(BaseModel):
    """label is one of: positive, neutral, negative; confidence is between 0.0 and 1.0."""

    label: str
    confidence: float
