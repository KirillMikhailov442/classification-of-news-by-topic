
from pathlib import Path

import joblib

MODEL_PATH = Path(__file__).resolve().parents[2] / "model" / "news_classifier.pkl"

CLASSES = ["business", "entertainment", "politics", "sport", "tech"]

class ClassifierService:

    def __init__(self) -> None:
        self._model = None

    def get_model(self):
        if self._model is None:
            if not MODEL_PATH.exists():
                raise FileNotFoundError(
                    f"Модель не найдена: {MODEL_PATH}. "
                    "Сначала запустите: uv run --project backend python -m ml.main"
                )
            self._model = joblib.load(MODEL_PATH)
        return self._model

    def predict(self, text: str) -> tuple[str, float, dict[str, float]]:
        model = self.get_model()
        probabilities_array = model.predict_proba([text])[0]

        probabilities = {
            class_name: round(float(probability), 4)
            for class_name, probability in zip(CLASSES, probabilities_array)
        }
        best_index = probabilities_array.argmax()

        return (
            CLASSES[best_index],
            round(float(probabilities_array[best_index]), 4),
            probabilities,
        )

classifier_service = ClassifierService()
