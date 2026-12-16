
from pydantic import BaseModel

class PredictRequest(BaseModel):

    text: str

class PredictResponse(BaseModel):

    category: str
    confidence: float
    probabilities: dict[str, float]
