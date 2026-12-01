import logging
from typing import Literal

import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.models.predictor import PurchaseIntentPredictor

# Configuring application logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="E-Commerce Purchase Intent API",
    description="Predicts purchase likelihood from browsing sessions.",
    version="1.0.0",
)

predictor = PurchaseIntentPredictor()


class SessionInput(BaseModel):
    Administrative: int = Field(ge=0)
    Administrative_Duration: float = Field(ge=0)
    Informational: int = Field(ge=0)
    Informational_Duration: float = Field(ge=0)
    ProductRelated: int = Field(ge=0)
    ProductRelated_Duration: float = Field(ge=0)

    BounceRates: float = Field(ge=0, le=1)
    ExitRates: float = Field(ge=0, le=1)
    SpecialDay: float = Field(ge=0, le=1)

    Month: Literal[
        "Aug", "Dec", "Feb", "Jul", "June", "Mar", "May", "Nov", "Oct", "Sep"
    ]

    OperatingSystems: Literal[1, 2, 3, 4, 5, 6, 7, 8]
    Browser: Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    Region: Literal[1, 2, 3, 4, 5, 6, 7, 8, 9]

    TrafficType: Literal[
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20
    ]

    VisitorType: Literal["New_Visitor", "Other", "Returning_Visitor"]

    Weekend: bool

    TotalPages: int = Field(ge=0)
    AverageTimePerPage: float = Field(ge=0)
    ProductEngagementRatio: float = Field(ge=0)
    IsReturningVisitor: Literal[0, 1]


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/predict")
def predict_purchase(session: SessionInput):
    try:
        session_data = pd.DataFrame([session.model_dump()])

        result = predictor.predict(session_data)

        logger.info("Prediction completed successfully")

        return result

    except Exception:
        logger.exception("Prediction failed")

        raise HTTPException(
            status_code=500, detail="An error occurred while generating the prediction."
        )
