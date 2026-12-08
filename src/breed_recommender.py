import json
import joblib
import pandas as pd

from src.config import (
    BREED_MODEL_PATH,
    BREED_METADATA_PATH,
    BREED_DATASET_PATH,
)


class BreedRecommender:

    def __init__(self):
        self.model = None
        self.metadata = None
        self.breed_data = None

        self.load_model()
        self.load_metadata()
        self.load_dataset()

    def load_model(self):
        if not BREED_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Breed model not found: {BREED_MODEL_PATH}"
            )

        self.model = joblib.load(BREED_MODEL_PATH)

    def load_metadata(self):
        if BREED_METADATA_PATH.exists():
            with open(BREED_METADATA_PATH, "r", encoding="utf-8") as file:
                self.metadata = json.load(file)

    def load_dataset(self):
        if not BREED_DATASET_PATH.exists():
            raise FileNotFoundError(
                f"Breed dataset not found: {BREED_DATASET_PATH}"
            )

        self.breed_data = pd.read_csv(BREED_DATASET_PATH)

    def recommend(
        self,
        production_goal,
        housing_system,
        climate_class,
        origin_climates,
        temperature_mean_c,
        relative_humidity_mean_pct,
    ):
        required_columns = [
            "production_goal",
            "housing_system",
            "climate_class",
            "origin_climates",
            "temperature_mean_c",
            "relative_humidity_mean_pct",
            "breed_mean_suitability",
        ]

        missing = [
            col for col in required_columns
            if col not in self.breed_data.columns
        ]

        if missing:
            raise ValueError(
                f"Missing dataset columns: {missing}"
            )

        breed_scores = (
            self.breed_data.groupby("breed_name")[
                "suitability_score"
            ].mean()
        )

        results = []

        for breed, score in breed_scores.items():

            input_data = pd.DataFrame([{
                "production_goal": production_goal,
                "housing_system": housing_system,
                "climate_class": climate_class,
                "origin_climates": origin_climates,
                "temperature_mean_c": float(temperature_mean_c),
                "relative_humidity_mean_pct": float(
                    relative_humidity_mean_pct
                ),
                "breed_mean_suitability": float(score),
            }], columns=required_columns)

            prediction = float(self.model.predict(input_data)[0])

            results.append({
                "breed": breed,
                "suitability": round(
                    max(0, min(100, prediction * 100)), 2
                ),
            })

        return sorted(
            results,
            key=lambda item: item["suitability"],
            reverse=True
        )[:5]