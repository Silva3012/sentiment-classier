from pydantic import BaseModel, Field


class SentimentRequest(BaseModel):
    text: str = Field(min_length=1)


class SentimentResponse(BaseModel):
    """label is one of: positive, neutral, negative; confidence is between 0.0 and 1.0."""

    label: str
    confidence: float
