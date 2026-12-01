# API Documentation

## 1. Overview

The E-Commerce Purchase Intent API is built with FastAPI. It is used to predict whether an e-commerce visitor is likely to make a purchase based on their browsing activity during a session.

The API uses the trained Logistic Regression model saved from the machine learning pipeline. It also uses SHAP to explain which features had the most influence on the prediction.

**Base URL (local):** `http://localhost:8000`

**Interactive API documentation:** `http://localhost:8000/docs`

## 2. Available Endpoints

The API currently has two main endpoints:

| Method | Endpoint   | Description                    |
| ------ | ---------- | ------------------------------ |
| GET    | `/health`  | Checks if the API is running   |
| POST   | `/predict` | Predicts whether a visitor will purchase |

## 3. Health Check

**Endpoint:** `/health`

**Method:** GET

This endpoint is used to check whether the API is running properly. It can be accessed directly through a browser or an API testing tool.

### Example response

```json
{
  "status": "healthy"
}
```

## 4. Purchase Prediction

**Endpoint:** `/predict`

**Method:** POST

This endpoint takes information about a visitor's browsing session and uses the trained model to predict the possibility of a purchase.

Along with the prediction, it also returns the purchase probability, confidence score and the top SHAP feature contributions.

### Input Parameters

The request should contain the following fields. Each field has its own data type and validation rules.

| Parameter               | Data Type | Validation                            |
| ----------------------- | --------- | ------------------------------------- |
| Administrative          | Integer   | Minimum 0                             |
| Administrative_Duration | Float     | Minimum 0                             |
| Informational           | Integer   | Minimum 0                             |
| Informational_Duration  | Float     | Minimum 0                             |
| ProductRelated          | Integer   | Minimum 0                             |
| ProductRelated_Duration | Float     | Minimum 0                             |
| BounceRates             | Float     | Between 0 and 1                       |
| ExitRates               | Float     | Between 0 and 1                       |
| SpecialDay              | Float     | Between 0 and 1                       |
| Month                   | String    | Allowed month categories              |
| OperatingSystems        | Integer   | 1 to 8                                |
| Browser                 | Integer   | 1 to 13                               |
| Region                  | Integer   | 1 to 9                                |
| TrafficType             | Integer   | 1 to 20                               |
| VisitorType             | String    | New_Visitor, Other, Returning_Visitor |
| Weekend                 | Boolean   | True or False                         |
| TotalPages              | Integer   | Minimum 0                             |
| AverageTimePerPage      | Float     | Minimum 0                             |
| ProductEngagementRatio  | Float     | Minimum 0                             |
| IsReturningVisitor      | Integer   | 0 or 1                                |

### Example Request

Below is an example of the data that can be sent to the `/predict` endpoint:

```json
{
  "Administrative": 2,
  "Administrative_Duration": 45.5,
  "Informational": 1,
  "Informational_Duration": 20.0,
  "ProductRelated": 15,
  "ProductRelated_Duration": 350.0,
  "BounceRates": 0.02,
  "ExitRates": 0.05,
  "SpecialDay": 0.0,
  "Month": "Nov",
  "OperatingSystems": 2,
  "Browser": 2,
  "Region": 1,
  "TrafficType": 3,
  "VisitorType": "Returning_Visitor",
  "Weekend": false,
  "TotalPages": 18,
  "AverageTimePerPage": 23.1,
  "ProductEngagementRatio": 0.83,
  "IsReturningVisitor": 1
}
```

## 5. Response Format

After receiving valid session data, the API returns the prediction result along with some additional information.

| Field                | Description                                                |
| -------------------- | ---------------------------------------------------------- |
| purchase_probability | Estimated probability that the visitor will make a purchase |
| predicted_class      | 1 for purchase and 0 for non-purchase                      |
| decision             | Purchase or Non-purchase                                   |
| confidence           | Probability associated with the predicted class           |
| top_features         | Five features with the largest absolute SHAP contributions |

### Example Response Structure

```json
{
  "purchase_probability": 0.1443,
  "predicted_class": 0,
  "decision": "Non-purchase",
  "confidence": 0.8557,
  "top_features": [
    {
      "feature": "example_feature_1",
      "contribution": -0.1234
    },
    {
      "feature": "example_feature_2",
      "contribution": 0.0876
    }
  ]
}
```

*The values and feature names shown above are only examples. The actual response will depend on the session data sent to the API.*

## 6. Prediction Logic

Whenever a prediction request is received, the API follows these steps:

1. The visitor's session data is sent to the API.
2. Pydantic checks the input data and validates the fields.
3. The saved Logistic Regression model calculates the purchase probability.
4. The probability is checked against the saved decision threshold.
5. Based on the threshold, the API decides whether the result is a purchase or non-purchase.
6. The confidence score is calculated from the predicted class and purchase probability.
7. SHAP calculates the contribution of different features, and the five most important contributions by absolute value are included in the response.

The confidence score is calculated based on the predicted result:

- If the prediction is a purchase, confidence is equal to the purchase probability.
- If the prediction is a non-purchase, confidence is equal to one minus the purchase probability.

## 7. Error Handling

The API uses Pydantic for input validation and FastAPI's built-in error handling to manage invalid requests and unexpected problems.

The following status codes are used:

| Status Code | Meaning                           |
| ----------- | --------------------------------- |
| 200         | Request completed successfully    |
| 422         | Invalid input or validation error |
| 500         | Internal prediction error         |

If the request contains missing fields or values that do not match the expected format, the API returns a validation error.

If something goes wrong while making a prediction, the exception is logged by the API and a general error message is returned instead of exposing internal details.

## 8. Running the API

The API runs along with the other project services using Docker Compose.

To build and start the containers, run:

```bash
docker compose up --build
```

Once the containers are running, the API can be accessed using these URLs:

- API: [http://localhost:8000](http://localhost:8000)
- Swagger documentation: [http://localhost:8000/docs](http://localhost:8000/docs)
- Health check: [http://localhost:8000/health](http://localhost:8000/health)

You can also test the `/predict` endpoint directly from Swagger UI. Open `/docs`, select the prediction endpoint, enter the session data and click **Execute** to see the response.