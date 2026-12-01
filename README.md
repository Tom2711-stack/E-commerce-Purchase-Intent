# E-Commerce Purchase-Intent Prediction with Explainable AI

An end-to-end machine learning project that predicts whether an e-commerce visitor is likely to make a purchase during a browsing session.

This project brings together machine learning, explainable AI, a FastAPI prediction service and an interactive Streamlit dashboard. It also includes MLflow for experiment tracking, Docker for containerisation and GitHub Actions for automated testing and code checks.

## Project Overview

The main aim of this project is to study visitor behaviour and predict whether a visitor is likely to purchase something based on their browsing activity during a session.

Along with making predictions, the system also explains the reasons behind them. This helps us understand which features played an important role in the model's decision.

### Key Features

- Predicts whether an e-commerce visitor is likely to make a purchase
- Explores the dataset and creates new behavioural features
- Trains and compares multiple machine learning models
- Investigates possible data leakage from PageValues
- Uses SHAP and LIME to understand model predictions
- Provides a FastAPI service for making predictions
- Includes an interactive Streamlit dashboard with six sections
- Tracks experiments and registers the selected model using MLflow
- Uses Docker to run the project in containers
- Uses GitHub Actions for automated formatting, linting, testing and Docker builds

## Technology Stack

| Area                | Technologies                     |
| ------------------- | -------------------------------- |
| Language            | Python                           |
| Data Processing     | Pandas, NumPy                    |
| Machine Learning    | Scikit-learn, LightGBM, CatBoost |
| Explainable AI      | SHAP, LIME                       |
| API                 | FastAPI, Pydantic                |
| Dashboard           | Streamlit, Plotly                |
| Experiment Tracking | MLflow                           |
| Testing             | Pytest                           |
| Code Quality        | Black, Ruff                      |
| Deployment          | Docker, Docker Compose           |
| CI/CD               | GitHub Actions                   |

## Project Architecture

The project is divided into different parts, where each part handles a specific task:

1. **Data Layer:** Loads the dataset and helps us understand visitor behaviour through data exploration.
2. **Machine Learning Layer:** Handles data preprocessing, feature creation, model training and evaluation.
3. **Explainability Layer:** Uses SHAP and LIME to understand how the model makes its predictions.
4. **Serving Layer:** Uses FastAPI to handle prediction requests and Streamlit to display the results.
5. **MLOps Layer:** Uses MLflow to track experiments, while Docker and GitHub Actions help with running and testing the project.

## Dataset and Feature Engineering

The project uses an e-commerce session dataset that contains information about visitor activity, page visits, time spent on pages, visitor details and purchase outcomes.

The target column is `Converted`:

- `0` – Visitor did not make a purchase
- `1` – Visitor made a purchase

I also created some additional features from the existing columns to get a better understanding of visitor behaviour:

- `TotalPages`
- `AverageTimePerPage`
- `ProductEngagementRatio`
- `IsReturningVisitor`

Some columns like Browser, Region, OperatingSystems and TrafficType contain integer codes. These are treated as categorical features during preprocessing instead of being treated as normal numerical values.

## PageValues Leakage Investigation

During the project, I also checked whether using PageValues could create a data leakage problem.

PageValues can contain information related to the pages visited during a session, which may not always be available when making a real-time prediction.

To understand its impact, I trained and compared models with and without this feature.

| Metric  | With PageValues | Without PageValues |
| ------- | --------------- | ------------------ |
| PR-AUC  | 0.8445          | 0.5340             |
| ROC-AUC | 0.9668          | 0.8416             |

There was a big difference in model performance after removing PageValues. This raised a concern that the feature might be providing information that would not be available at the actual prediction time.

Because of this, I decided to exclude PageValues from the final real-time model. This makes the prediction setup more realistic, even though the overall performance is lower.

## Model Evaluation

I trained and compared different machine learning models to see how well they could predict purchase intent.

I used several classification metrics for evaluation, especially PR-AUC and recall, to get a better idea of how the models performed on purchase sessions.

| Model                     | Accuracy | Precision | Recall | F1-score | PR-AUC | ROC-AUC |
| ------------------------- | -------- | --------- | ------ | -------- | ------ | ------- |
| Logistic Regression       | 0.7721   | 0.3879    | 0.7798 | 0.5181   | 0.5519 | 0.8475  |
| Decision Tree             | 0.7929   | 0.3485    | 0.3660 | 0.3571   | 0.2271 | 0.6193  |
| LightGBM                  | 0.7979   | 0.4167    | 0.7162 | 0.5268   | 0.5408 | 0.8403  |
| CatBoost                  | 0.7900   | 0.4070    | 0.7374 | 0.5245   | 0.5645 | 0.8479  |
| SMOTE Logistic Regression | 0.7683   | 0.3821    | 0.7692 | 0.5106   | 0.5486 | 0.8437  |
| Random Forest | 0.8567 | 0.5049 | 0.5782 | 0.5587 | 0.5340 | 0.8416 |
| XGBoost | 0.7979 | 0.4143 | 0.7056 | 0.5228 | 0.5378 | 0.8391 |

After comparing the results, I selected a tuned Logistic Regression pipeline as the final model for real-time predictions.

The trained model and its decision threshold are saved as separate files. The prediction service loads these saved files, so there is no need to train the model again whenever the application starts.

### Final Saved Model Evaluation

The final Logistic Regression pipeline was evaluated separately using the saved model and the decision threshold of 0.6.

| Metric | Final Score |
|---|---:|
| Accuracy | 0.8296 |
| Precision | 0.4705 |
| Recall | 0.6764 |
| F1-score | 0.5550 |
| PR-AUC | 0.5599 |
| ROC-AUC | 0.8499 |

The decision threshold is stored in `models/decision_threshold.joblib` and loaded by the prediction API.

These results represent the final saved model evaluation and are separate from the earlier model-comparison experiment results.

## Explainable AI

I used two different techniques to understand how the model makes its predictions.

**SHAP**

- Shows how different features affect a prediction.
- Helps understand which features have more influence on the model overall.
- Can also explain the result of an individual prediction.

**LIME**

- Focuses on explaining individual predictions.
- Shows which features influenced a particular result.
- Makes it easier to understand why the model predicted that a visitor is likely or unlikely to purchase.

Both techniques are included in the project to make the model's decisions easier to understand.

## Streamlit Dashboard

I built an interactive Streamlit dashboard with six main sections. Each section focuses on a different part of the project.

1. Overview
2. Live Session Scoring
3. Funnel and Cohort Analytics
4. Model Comparison
5. Explainability
6. Performance Metrics

The dashboard uses the saved model files or communicates with the API to make predictions. It does not train the model again when the application is started.

## FastAPI Service

I also created a FastAPI application to handle prediction requests.

The API provides the following endpoints:

| Endpoint   | Purpose                              |
| ---------- | ------------------------------------ |
| `/health`  | Checks whether the API is running    |
| `/predict` | Takes session data and returns a prediction |

The API also provides interactive documentation through Swagger UI, which can be accessed at `/docs`.

Input data is checked using Pydantic to make sure the request follows the expected format.

## MLflow Tracking

I used MLflow to keep track of model experiments, parameters and evaluation metrics.

It also helps keep the training runs organised and makes it easier to compare different experiments.

The selected model was logged in MLflow along with its model signature and registered in the Model Registry.

The registered model name is `PurchaseIntentModel`.

## Run the Project Locally with Docker

### Prerequisites

- Docker Desktop
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Tom2711-stack/E-commerce-Purchase-Intent.git
cd E-commerce-Purchase-Intent
```

### 2. Build and start the containers

```bash
docker compose up --build
```

### 3. Open the applications

After the containers start successfully, you can access the applications using these URLs:

| Application         | URL                                                          |
| ------------------- | ------------------------------------------------------------ |
| Streamlit Dashboard | [http://localhost:8501](http://localhost:8501)               |
| FastAPI             | [http://localhost:8000](http://localhost:8000)               |
| Swagger API Docs    | [http://localhost:8000/docs](http://localhost:8000/docs)     |
| API Health Check    | [http://localhost:8000/health](http://localhost:8000/health) |

To stop all running containers:

```bash
docker compose down
```

## Testing and Code Quality

I used a few tools to check the code and make sure everything is working as expected.

- **Black** checks whether the Python code follows the formatting rules.
- **Ruff** checks the code for common issues and linting errors.
- **Pytest** runs automated tests to check different parts of the project.

You can run these checks locally using the following commands:

```bash
black --check app src dashboard tests
ruff check app src dashboard tests
python -m pytest -q
```

I also added a GitHub Actions workflow that automatically runs formatting checks, linting, tests and Docker image builds whenever changes are pushed to the repository.

## Repository

GitHub: [https://github.com/Tom2711-stack/E-commerce-Purchase-Intent](https://github.com/Tom2711-stack/E-commerce-Purchase-Intent)

## Future Improvements

There are still a few things that can be added to improve the project further:

- Deploying the application on AWS using services like ECR and ECS
- Adding model monitoring and data drift detection
- Improving probability calibration
- Trying further model optimisation and evaluation

## Author

This project was developed as an individual machine learning capstone project.