from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_prediction():
    session = {
        "Administrative": 0,
        "Administrative_Duration": 0.0,
        "Informational": 0,
        "Informational_Duration": 0.0,
        "ProductRelated": 8,
        "ProductRelated_Duration": 481.1911,
        "BounceRates": 0.024147,
        "ExitRates": 0.078267,
        "SpecialDay": 0.0,
        "Month": "Feb",
        "OperatingSystems": 3,
        "Browser": 2,
        "Region": 1,
        "TrafficType": 3,
        "VisitorType": "Returning_Visitor",
        "Weekend": False,
        "TotalPages": 8,
        "AverageTimePerPage": 60.1488875,
        "ProductEngagementRatio": 1.0,
        "IsReturningVisitor": 1,
    }

    response = client.post("/predict", json=session)

    assert response.status_code == 200
    assert "purchase_probability" in response.json()
    assert "predicted_class" in response.json()


def test_invalid_prediction():
    session = {"BounceRates": 1.5}

    response = client.post("/predict", json=session)

    assert response.status_code == 422
