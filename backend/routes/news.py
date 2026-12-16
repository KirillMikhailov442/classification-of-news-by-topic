from fastapi import APIRouter, HTTPException

from dto.predict_dto import PredictRequest, PredictResponse
from dto.stats_dto import StatsResponse
from services.classifier import classifier_service
from services.dataset import dataset_service
from utils.validation import validate_text

router = APIRouter()


@router.get("/health")
def health():
    try:
        classifier_service.get_model()
        return {"status": "ok", "detail": "ok"}
    except FileNotFoundError as error:
        return {"status": "model_not_found", "detail": str(error)}


@router.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest) -> PredictResponse:
    error = validate_text(request.text)
    if error:
        raise HTTPException(status_code=400, detail=error)

    category, confidence, probabilities = classifier_service.predict(request.text)
    return PredictResponse(
        category=category,
        confidence=confidence,
        probabilities=probabilities,
    )


@router.get("/stats", response_model=StatsResponse)
def stats() -> StatsResponse:
    return StatsResponse(**dataset_service.get_stats())
