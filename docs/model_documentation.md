# Model Documentation – E-Commerce Purchase Intent Prediction

## 1. Model Overview

- Model: Tuned Logistic Regression
- Task: Binary classification
- Objective: Predict whether an e-commerce visitor is likely to make a purchase during a browsing session
- Target: `Converted` (0 = Non-purchase, 1 = Purchase)
- Framework: Scikit-learn
- Saved model: `purchase_intent_model.joblib`
- Decision threshold: 0.6

The final model is built using a Scikit-learn Pipeline that includes both the preprocessing steps and the trained Logistic Regression model.

This makes sure that the same data preparation steps are followed during model evaluation and when the API receives new session data for prediction.

## 2. Final Model Performance

The saved model was tested on the test dataset using the selected decision threshold of 0.6.

The final evaluation results are shown below:

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 0.8296 |
| Precision | 0.4705 |
| Recall    | 0.6764 |
| F1-score  | 0.5550 |
| PR-AUC    | 0.5599 |
| ROC-AUC   | 0.8499 |

PR-AUC and recall were given more attention during evaluation because the dataset has more non-purchase sessions than purchase sessions.

The model is able to identify a good portion of actual purchase sessions. However, the precision score also shows that some visitors predicted as potential buyers do not actually make a purchase.

## 3. Decision Threshold

The final model uses a decision threshold of 0.6 to decide whether a visitor is likely to make a purchase.

The prediction is made using the following rule:

- If the purchase probability is greater than or equal to 0.6, the result is Purchase.
- If the purchase probability is below 0.6, the result is Non-purchase.

The threshold is stored separately in `decision_threshold.joblib`. The prediction API loads this file and uses the saved value when making predictions.

## 4. PageValues Leakage Investigation

During model development, I also checked whether the PageValues feature could cause a data leakage problem.

The reason for checking this feature was that it might contain information that becomes available later in a visitor's browsing session, rather than at the time when a real-time prediction needs to be made.

A Random Forest experiment was performed to compare the model results with and without PageValues.

The results were:

| Metric  | With PageValues | Without PageValues |
| ------- | --------------- | ------------------ |
| PR-AUC  | 0.8445          | 0.5340             |
| ROC-AUC | 0.9668          | 0.8416             |

There was a noticeable drop in performance after removing PageValues. This raised a concern that the feature might be giving the model access to information that would not be available during an actual real-time prediction.

Because of this, I decided not to include PageValues in the final real-time model. The idea was to make sure the model works with information that can be collected while a visitor is still browsing the website.

## 5. Explainability

I used SHAP to get a better understanding of how different features affect the model's predictions.

The project includes the following explanations:

- Global feature importance to understand which features have more influence on the model overall.
- Local explanations to see which features affected the prediction for a particular session.
- Top contributing features that are also returned by the prediction API.

I also explored LIME during model analysis to understand individual predictions from another perspective.

These techniques help make the model easier to understand instead of only showing the final prediction.

## 6. Saved Model Artifacts

The following files are saved and used by different parts of the project:

- `purchase_intent_model.joblib` – Contains the trained preprocessing pipeline and Logistic Regression model.
- `decision_threshold.joblib` – Stores the selected decision threshold used for classification.
- `shap_explainer.joblib` – Saved SHAP explainer used for generating explanations.
- `shap_feature_names.joblib` – Contains the feature names after preprocessing.
- `shap_values.joblib` – Stores the calculated SHAP values.
- `X_explain.joblib` – Contains the data used for model explanations.

These saved files make it possible to reuse the trained model and its explanations without running the complete training process again.

## 7. Intended Use

The main purpose of this model is to study e-commerce browsing sessions and identify visitors who may have a higher chance of making a purchase.

It can be used to understand how different browsing activities and session details are related to purchase behaviour.

The project also demonstrates how machine learning and explainable AI can be used together to support conversion-related analysis.

However, the prediction is only an estimate. It does not guarantee that a visitor will or will not make a purchase.

## 8. Limitations

There are a few limitations to keep in mind when using this model:

- The model was trained using a specific e-commerce session dataset.
- Its performance may be different when tested on data from other websites or different time periods.
- The precision score is relatively low, so some visitors predicted as potential buyers may not actually purchase anything.
- PageValues is not included in the real-time model because of the possible data leakage issue.
- The quality of predictions depends on the session information provided to the model.

Before using this model in an actual business environment, it should be tested on more real-world data and its performance should be monitored regularly.