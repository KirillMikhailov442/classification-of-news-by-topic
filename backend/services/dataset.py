
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "bbc-text.csv"

class DatasetService:

    def __init__(self) -> None:
        self._dataset: pd.DataFrame | None = None

    def get_dataset(self) -> pd.DataFrame:
        if self._dataset is None:
            dataset = pd.read_csv(DATA_PATH)
            dataset["text_length"] = dataset["text"].str.len()
            self._dataset = dataset
        return self._dataset

    def get_stats(self) -> dict:
        dataset = self.get_dataset()
        by_category = dataset.groupby("category").agg(
            count=("text", "size"),
            avg_length=("text_length", "mean"),
        )
        return {
            "total_articles": int(len(dataset)),
            "num_categories": int(dataset["category"].nunique()),
            "categories": [
                {
                    "name": category,
                    "count": int(row["count"]),
                    "avg_length": int(row["avg_length"]),
                }
                for category, row in by_category.iterrows()
            ],
        }

dataset_service = DatasetService()
