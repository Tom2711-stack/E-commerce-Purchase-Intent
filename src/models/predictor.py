from pathlib import Path

import joblib
import numpy as np
import pandas as pd


class PurchaseIntentPredictor:
    # Loading trained model and generate purchase predictions

    def __init__(self):
        project_dir = Path(__file__).resolve().parents[2]
        models_dir = project_dir / "models"

        self.model = joblib.load(models_dir / "purchase_intent_model.joblib")
        self.threshold = joblib.load(models_dir / "decision_threshold.joblib")
        self.explainer = joblib.load(models_dir / "shap_explainer.joblib")
        self.feature_names = joblib.load(models_dir / "shap_feature_names.joblib")

    def predict(self, data: pd.DataFrame) -> dict:
        # Predicting purchase probability and explain the result

        probability = float(self.model.predict_proba(data)[0][1])
        predicted_class = int(probability >= self.threshold)

        confidence = probability if predicted_class == 1 else 1 - probability

        transformed_data = self.model.named_steps["preprocessor"].transform(data)

        if hasattr(transformed_data, "toarray"):
            transformed_data = transformed_data.toarray()

        shap_result = self.explainer(transformed_data)
        shap_values = np.asarray(shap_result.values)[0]

        top_indices = np.argsort(np.abs(shap_values))[::-1][:5]

        top_features = [
            {
                "feature": self.feature_names[i],
                "contribution": round(float(shap_values[i]), 4),
            }
            for i in top_indices
        ]

        return {
            "purchase_probability": round(probability, 4),
            "predicted_class": predicted_class,
            "decision": ("Purchase" if predicted_class == 1 else "Non-purchase"),
            "confidence": round(confidence, 4),
            "top_features": top_features,
        }
