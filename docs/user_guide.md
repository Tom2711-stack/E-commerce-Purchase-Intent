# User Guide – E-Commerce Purchase Intent Dashboard

## 1. Introduction

The E-Commerce Purchase Intent Dashboard allows users to explore visitor browsing behaviour and predict whether someone visiting an e-commerce website is likely to make a purchase.

The dashboard is built with Streamlit and uses a FastAPI service to handle live predictions.

It has six main sections where users can explore predictions, visitor behaviour, model performance and explanations of how the model makes its decisions.

## 2. Opening the Dashboard

First, start the application using Docker Compose:

```bash
docker compose up
```

Once the containers are running, open the following link in your browser:

[http://localhost:8501](http://localhost:8501)

Make sure the FastAPI service is also running because the dashboard needs it to make live predictions.

You can check the API connection status from the sidebar:

- API Connected means the dashboard is successfully communicating with the prediction service.
- API Disconnected means the API is currently not responding or the connection could not be established.

## 3. Dashboard Sections

### 3.1 Overview

The Overview section gives a basic introduction to the project along with some information about the dataset.

It displays the following details:

- Total sessions: 12,000
- Training sessions: 9,600
- Testing sessions: 2,400
- Input features: 21

This section is useful for getting a quick idea about the dataset and what the project is trying to achieve.

### 3.2 Live Prediction

The Live Prediction section allows users to enter details about a visitor's browsing session and check whether they are likely to make a purchase.

The input form is divided into three parts to make it easier to enter the information.

**Browsing Activity**

- Administrative pages and duration
- Informational pages and duration
- Product-related pages and duration
- Bounce rate
- Exit rate
- Special day
- Month
- Visitor type
- Weekend status

**Technical Information**

- Operating system
- Browser
- Region
- Traffic type

**Engineered Features**

- Total pages
- Average time per page
- Product engagement ratio
- Returning visitor indicator

After filling in the required session details, click **Predict Purchase** to get the result.

The dashboard sends the entered information to the FastAPI `/predict` endpoint, which processes the data and returns the prediction.

### Understanding the Prediction Result

After the prediction is completed, the dashboard displays three main results:

- **Purchase Probability:** Shows how likely the visitor is to make a purchase.
- **Decision:** Displays whether the prediction is Purchase or Non-purchase.
- **Confidence:** Shows the probability associated with the predicted class.

Below the prediction result, the dashboard also displays the top contributing features returned by the API using SHAP.

These contributions give an idea of which session details influenced the model's prediction and in which direction.

### 3.3 Funnel and Cohort Analytics

This section is mainly used to explore different purchase patterns and understand how visitors behave during their sessions.

It includes:

- Overall purchase conversion
- Distribution of purchase and non-purchase sessions
- Monthly purchase conversion
- Conversion based on visitor type
- Weekday and weekend behaviour
- Browsing activity across different page categories

The charts are interactive, so users can explore the results and get a better understanding of visitor behaviour.

### 3.4 Model Comparison

This section shows the results of the five machine learning models that were trained and evaluated during the project.

The models included are:

- Logistic Regression
- Decision Tree
- LightGBM
- CatBoost
- SMOTE Logistic Regression

Users can view the results in a table and choose a particular metric to compare the models through an interactive bar chart.

The available evaluation metrics are:

- Accuracy
- Precision
- Recall
- F1-score
- PR-AUC
- ROC-AUC

This section makes it easier to compare the models and understand where each model performed better or worse.

### 3.5 Explainability

This section uses SHAP to show how different features affect the predictions made by the trained model.

It has two main parts:

**Global Feature Importance**

This view displays the top 15 features based on their average absolute SHAP values.

It helps identify which features have the most influence on the model's predictions overall.

**Local Prediction Explanation**

In this view, users can select a test session using a slider.

After selecting a session, the dashboard displays the top 10 features that influenced the model's output for that particular session.

- Positive SHAP values push the model output higher.
- Negative SHAP values push the model output lower.

This is useful for understanding why the model gave a particular prediction instead of just looking at the final result.

### 3.6 Performance Metrics

This section displays the saved evaluation results of the final Logistic Regression model.

The following metrics are shown:

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 0.7721 |
| Precision | 0.3879 |
| Recall    | 0.7798 |
| F1-score  | 0.5181 |
| PR-AUC    | 0.5519 |
| ROC-AUC   | 0.8475 |

There is also an interactive chart that gives a visual overview of these scores.

These values come from the model's recorded evaluation results. They are not calculated again every time someone opens the dashboard.

## 4. Important Notes

A few things to keep in mind while using the dashboard:

- The dashboard loads the saved model files and does not train the model again.
- The FastAPI service must be running to make live predictions.
- Funnel and cohort analytics use the dataset available in the `dataset` folder.
- Model comparison and performance metrics show the evaluation results saved from earlier experiments.
- SHAP explanations are generated using the saved explanation artifacts.

## 5. Stopping the Application

When you are finished using the dashboard, run the following command in your terminal to stop the Docker containers:

```bash
docker compose down
```

## 6. API Documentation

For more details about the API, including available endpoints, input fields, prediction responses and error handling, refer to the API documentation:

`docs/api.md`