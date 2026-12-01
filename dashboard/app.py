import json
import os
import urllib.error
import urllib.request
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Page

st.set_page_config(
    page_title="Purchase Intent Dashboard", page_icon="🛒", layout="wide"
)

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

DATA_PATH = (
    Path(__file__).resolve().parent.parent / "dataset" / "ecommerce_sessions.csv"
)


# Dataset


@st.cache_data
def load_dataset():
    return pd.read_csv(DATA_PATH)


# Main header

st.title("E-Commerce Purchase Intent Dashboard")
st.write("Monitor customer behaviour and predict purchase intent.")


# Sidebar navigation

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Select a section",
    [
        "Overview",
        "Live Prediction",
        "Funnel & Cohort Analytics",
        "Model Comparison",
        "Explainability",
        "Performance Metrics",
    ],
)


# API STATUS

st.sidebar.subheader("API Status")

try:
    urllib.request.urlopen(f"{API_URL}/health", timeout=3)
    st.sidebar.success("API Connected")
except (urllib.error.URLError, TimeoutError):
    st.sidebar.error("API Disconnected")


# OVERVIEW

if page == "Overview":

    st.header("Project Overview")

    st.write("""
        This dashboard predicts whether an e-commerce visitor is likely
        to make a purchase based on their browsing activity.
        """)

    st.divider()

    st.subheader("Dataset")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sessions", "12,000")
    col2.metric("Training Sessions", "9,600")
    col3.metric("Testing Sessions", "2,400")
    col4.metric("Input Features", "21")

    st.divider()

    st.subheader("About the Project")

    st.write("""
        The project uses Machine Learning to analyse customer browsing
        behaviour and estimate purchase intent.

        It also uses Explainable AI techniques to understand which
        features influence the model's predictions.
        """)

    st.info(
        "Use the navigation menu to explore predictions, analytics "
        "and model explanations."
    )


# Live prediction

elif page == "Live Prediction":

    st.header("Live Purchase Prediction")

    st.write("Enter browsing session details to predict purchase likelihood.")

    with st.form("prediction_form"):

        st.subheader("Browsing Activity")

        col1, col2 = st.columns(2)

        with col1:
            administrative = st.number_input(
                "Administrative Pages", min_value=0, value=0
            )
            administrative_duration = st.number_input(
                "Administrative Duration", min_value=0.0, value=0.0
            )
            informational = st.number_input("Informational Pages", min_value=0, value=0)
            informational_duration = st.number_input(
                "Informational Duration", min_value=0.0, value=0.0
            )
            product_related = st.number_input(
                "Product Related Pages", min_value=0, value=8
            )
            product_duration = st.number_input(
                "Product Related Duration", min_value=0.0, value=481.19
            )

        with col2:
            bounce_rate = st.number_input(
                "Bounce Rate", min_value=0.0, max_value=1.0, value=0.02
            )
            exit_rate = st.number_input(
                "Exit Rate", min_value=0.0, max_value=1.0, value=0.08
            )
            special_day = st.number_input(
                "Special Day", min_value=0.0, max_value=1.0, value=0.0
            )

            month = st.selectbox(
                "Month",
                ["Aug", "Dec", "Feb", "Jul", "June", "Mar", "May", "Nov", "Oct", "Sep"],
            )

            visitor_type = st.selectbox(
                "Visitor Type", ["New_Visitor", "Other", "Returning_Visitor"]
            )

            weekend = st.checkbox("Weekend")

        st.subheader("Technical Information")

        col3, col4 = st.columns(2)

        with col3:
            operating_system = st.selectbox("Operating System", list(range(1, 9)))
            browser = st.selectbox("Browser", list(range(1, 14)))
            region = st.selectbox("Region", list(range(1, 10)))

        with col4:
            traffic_type = st.selectbox("Traffic Type", list(range(1, 21)))

        st.subheader("Engineered Features")

        total_pages = st.number_input("Total Pages", min_value=0, value=8)
        average_time = st.number_input(
            "Average Time Per Page", min_value=0.0, value=60.15
        )
        engagement_ratio = st.number_input(
            "Product Engagement Ratio", min_value=0.0, value=1.0
        )
        returning_visitor = st.selectbox("Is Returning Visitor", [0, 1])

        submitted = st.form_submit_button("Predict Purchase")

    if submitted:

        session_data = {
            "Administrative": administrative,
            "Administrative_Duration": administrative_duration,
            "Informational": informational,
            "Informational_Duration": informational_duration,
            "ProductRelated": product_related,
            "ProductRelated_Duration": product_duration,
            "BounceRates": bounce_rate,
            "ExitRates": exit_rate,
            "SpecialDay": special_day,
            "Month": month,
            "OperatingSystems": operating_system,
            "Browser": browser,
            "Region": region,
            "TrafficType": traffic_type,
            "VisitorType": visitor_type,
            "Weekend": weekend,
            "TotalPages": total_pages,
            "AverageTimePerPage": average_time,
            "ProductEngagementRatio": engagement_ratio,
            "IsReturningVisitor": returning_visitor,
        }

        try:
            request = urllib.request.Request(
                f"{API_URL}/predict",
                data=json.dumps(session_data).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )

            with urllib.request.urlopen(request, timeout=30) as response:
                result = json.loads(response.read().decode("utf-8"))

            st.subheader("Prediction Result")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Purchase Probability", f"{result['purchase_probability'] * 100:.2f}%"
            )

            col2.metric("Decision", result["decision"])

            col3.metric("Confidence", f"{result['confidence'] * 100:.2f}%")

            st.subheader("Top Contributing Features")

            for feature in result.get("top_features", []):
                st.write(f"**{feature['feature']}**: " f"{feature['contribution']:.4f}")

        except urllib.error.HTTPError as error:
            st.error(f"API error: {error.read().decode('utf-8')}")

        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            st.error(f"Could not connect to the prediction API: {error}")


elif page == "Funnel & Cohort Analytics":

    st.header("Funnel & Cohort Analytics")

    st.write("Explore purchase conversion patterns and customer browsing behaviour.")

    try:
        df = load_dataset()

        # Comparison overview

        st.subheader("Purchase Conversion Overview")

        total_sessions = len(df)
        purchase_sessions = int(df["Converted"].sum())
        non_purchase_sessions = total_sessions - purchase_sessions
        conversion_rate = df["Converted"].mean() * 100

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Sessions", f"{total_sessions:,}")
        col2.metric("Purchase Sessions", f"{purchase_sessions:,}")
        col3.metric("Conversion Rate", f"{conversion_rate:.2f}%")

        st.divider()

        # Purchase distribution

        st.subheader("Purchase vs Non-Purchase Sessions")

        conversion_data = pd.DataFrame(
            {
                "Session Type": ["Purchase", "Non-Purchase"],
                "Sessions": [purchase_sessions, non_purchase_sessions],
            }
        )

        fig1 = px.pie(
            conversion_data,
            names="Session Type",
            values="Sessions",
            hole=0.45,
            title="Session Distribution",
        )

        st.plotly_chart(fig1, use_container_width=True)

        st.divider()

        # Mnthly conversions

        st.subheader("Monthly Purchase Conversion")

        month_order = [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "June",
            "Jul",
            "Aug",
            "Sep",
            "Oct",
            "Nov",
            "Dec",
        ]

        monthly_data = (
            df.groupby("Month", observed=True)
            .agg(Sessions=("Converted", "size"), Conversion_Rate=("Converted", "mean"))
            .reset_index()
        )

        monthly_data["Conversion_Rate"] *= 100

        monthly_data["Month"] = pd.Categorical(
            monthly_data["Month"], categories=month_order, ordered=True
        )

        monthly_data = monthly_data.sort_values("Month")

        fig2 = px.bar(
            monthly_data,
            x="Month",
            y="Conversion_Rate",
            hover_data=["Sessions"],
            title="Conversion Rate by Month",
            labels={"Conversion_Rate": "Conversion Rate (%)", "Month": "Month"},
        )

        st.plotly_chart(fig2, use_container_width=True)

        st.divider()

        # Visitor type

        st.subheader("Conversion by Visitor Type")

        visitor_data = (
            df.groupby("VisitorType")
            .agg(Sessions=("Converted", "size"), Conversion_Rate=("Converted", "mean"))
            .reset_index()
        )

        visitor_data["Conversion_Rate"] *= 100

        fig3 = px.bar(
            visitor_data,
            x="VisitorType",
            y="Conversion_Rate",
            hover_data=["Sessions"],
            title="Visitor Type vs Conversion Rate",
            labels={
                "VisitorType": "Visitor Type",
                "Conversion_Rate": "Conversion Rate (%)",
            },
        )

        st.plotly_chart(fig3, use_container_width=True)

        st.divider()

        # Weekday ad Weekend analysis

        st.subheader("Weekday vs Weekend Behaviour")

        df["Day Type"] = df["Weekend"].map({True: "Weekend", False: "Weekday"})

        weekend_data = (
            df.groupby("Day Type")
            .agg(Sessions=("Converted", "size"), Conversion_Rate=("Converted", "mean"))
            .reset_index()
        )

        weekend_data["Conversion_Rate"] *= 100

        fig4 = px.bar(
            weekend_data,
            x="Day Type",
            y="Conversion_Rate",
            hover_data=["Sessions"],
            title="Conversion Rate by Day Type",
            labels={"Day Type": "Day Type", "Conversion_Rate": "Conversion Rate (%)"},
        )

        st.plotly_chart(fig4, use_container_width=True)

        st.divider()

        # BROWSING ACTIVITY

        st.subheader("Browsing Activity by Page Category")

        browsing_data = pd.DataFrame(
            {
                "Page Category": ["Administrative", "Informational", "Product Related"],
                "Sessions with Activity": [
                    (df["Administrative"] > 0).sum(),
                    (df["Informational"] > 0).sum(),
                    (df["ProductRelated"] > 0).sum(),
                ],
            }
        )

        fig5 = px.bar(
            browsing_data,
            x="Page Category",
            y="Sessions with Activity",
            title="Sessions with Activity in Each Page Category",
            labels={
                "Page Category": "Page Category",
                "Sessions with Activity": "Number of Sessions",
            },
        )

        st.plotly_chart(fig5, use_container_width=True)

        st.caption(
            "Page category counts can overlap because a session may "
            "include more than one type of page."
        )

    except FileNotFoundError:
        st.error(
            f"Dataset not found at: {DATA_PATH}. "
            "Please check the dataset folder and CSV filename."
        )

    except (OSError, ValueError, TypeError, KeyError) as error:
        st.error(f"Could not load analytics: {error}")


# Model comparison

elif page == "Model Comparison":
    st.title("Model Comparison")
    st.write("Compare the performance of different machine learning models.")

    model_results = pd.DataFrame(
        {
            "Model": [
                "Logistic Regression",
                "Decision Tree",
                "LightGBM",
                "CatBoost",
                "SMOTE Logistic Regression",
                "Random Forest",
                "XGBoost",
            ],
            "Accuracy": [0.7721, 0.7929, 0.7979, 0.7900, 0.7683],
            "Precision": [0.3879, 0.3485, 0.4167, 0.4070, 0.3821],
            "Recall": [0.7798, 0.3660, 0.7162, 0.7374, 0.7692],
            "F1-Score": [0.5181, 0.3571, 0.5268, 0.5245, 0.5106],
            "PR-AUC": [0.5519, 0.2271, 0.5408, 0.5645, 0.5486],
            "ROC-AUC": [0.8475, 0.6193, 0.8403, 0.8479, 0.8437],
        }
    )

    st.subheader("Model Performance Table")
    st.dataframe(
        model_results.style.format(
            {
                "Accuracy": "{:.4f}",
                "Precision": "{:.4f}",
                "Recall": "{:.4f}",
                "F1-Score": "{:.4f}",
                "PR-AUC": "{:.4f}",
                "ROC-AUC": "{:.4f}",
            }
        ),
        use_container_width=True,
    )

    st.subheader("Compare Evaluation Metrics")

    selected_metric = st.selectbox(
        "Choose a metric",
        ["PR-AUC", "ROC-AUC", "Accuracy", "Precision", "Recall", "F1-Score"],
    )

    fig = px.bar(
        model_results,
        x="Model",
        y=selected_metric,
        color="Model",
        title=f"Model Comparison - {selected_metric}",
        text_auto=".3f",
    )

    fig.update_layout(yaxis_range=[0, 1], showlegend=False)

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Key Observations")

    st.write("""
    - CatBoost achieved the highest PR-AUC among these recorded results.
    - Logistic Regression achieved strong recall.
    - Decision Tree performed lower than the other models on most metrics.
    - The final real-time model uses Logistic Regression without PageValues
      to avoid possible data leakage.
    """)


# Explanability

elif page == "Explainability":
    st.title("Model Explainability")
    st.write("Understand how different features influence purchase predictions.")

    import joblib
    import numpy as np

    MODELS_DIR = Path(__file__).resolve().parent.parent / "models"

    @st.cache_resource
    def load_shap_artifacts():
        explainer = joblib.load(MODELS_DIR / "shap_explainer.joblib")
        feature_names = joblib.load(MODELS_DIR / "shap_feature_names.joblib")
        shap_values = joblib.load(MODELS_DIR / "shap_values.joblib")
        X_explain = joblib.load(MODELS_DIR / "X_explain.joblib")

        return explainer, feature_names, shap_values, X_explain

    try:
        explainer, feature_names, shap_values, X_explain = load_shap_artifacts()

        # Global feature importance
        st.subheader("Global Feature Importance")
        st.write("These features have the largest average impact on model predictions.")

        importance = np.abs(shap_values.values).mean(axis=0)

        importance_df = (
            pd.DataFrame({"Feature": feature_names, "Importance": importance})
            .sort_values("Importance", ascending=False)
            .head(15)
        )

        fig = px.bar(
            importance_df.sort_values("Importance"),
            x="Importance",
            y="Feature",
            orientation="h",
            title="Top 15 Important Features",
        )

        st.plotly_chart(fig, use_container_width=True)

        # Local explanation
        st.subheader("Local Prediction Explanation")
        st.write("Explore how features influenced an individual test session.")

        sample_index = st.slider(
            "Select a test session", min_value=0, max_value=len(X_explain) - 1, value=0
        )

        local_values = shap_values.values[sample_index]

        local_df = pd.DataFrame({"Feature": feature_names, "SHAP Value": local_values})

        local_df["Absolute Impact"] = local_df["SHAP Value"].abs()

        local_df = local_df.sort_values("Absolute Impact", ascending=False).head(10)

        fig = px.bar(
            local_df.sort_values("SHAP Value"),
            x="SHAP Value",
            y="Feature",
            orientation="h",
            title="Top 10 Features Affecting This Prediction",
            color="SHAP Value",
            color_continuous_midpoint=0,
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "Positive SHAP values push the model output higher, "
            "while negative values push it lower."
        )

    except FileNotFoundError as e:
        st.error(f"SHAP file not found: {e}")

    except (OSError, ValueError, ImportError, AttributeError) as e:
        st.error(f"Could not load SHAP explanations: {e}")


# Performance metrics

elif page == "Performance Metrics":
    st.title("Model Performance Metrics")
    st.write("Evaluation results of the final Logistic Regression model.")

    # Final Logistic Regression evaluation results
    accuracy = 0.8296
    precision = 0.4705
    recall = 0.6764
    f1_score = 0.5550
    pr_auc = 0.5599
    roc_auc = 0.8499
    decision_threshold = 0.6

    # Display metric cards
    col1, col2, col3 = st.columns(3)

    col1.metric("Accuracy", f"{accuracy:.4f}")
    col2.metric("Precision", f"{precision:.4f}")
    col3.metric("Recall", f"{recall:.4f}")

    col4, col5, col6 = st.columns(3)

    col4.metric("F1-Score", f"{f1_score:.4f}")
    col5.metric("PR-AUC", f"{pr_auc:.4f}")
    col6.metric("ROC-AUC", f"{roc_auc:.4f}")

    st.divider()

    # Metric comparison chart
    st.subheader("Evaluation Metrics Overview")

    metrics_df = pd.DataFrame(
        {
            "Metric": [
                "Accuracy",
                "Precision",
                "Recall",
                "F1-Score",
                "PR-AUC",
                "ROC-AUC",
            ],
            "Score": [accuracy, precision, recall, f1_score, pr_auc, roc_auc],
        }
    )

    fig = px.bar(
        metrics_df,
        x="Metric",
        y="Score",
        text_auto=".3f",
        title="Final Model Evaluation",
    )

    fig.update_layout(yaxis_range=[0, 1])

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Interpretation
    st.subheader("Performance Interpretation")

    st.write("""
    - The model achieved an accuracy of approximately 77%.
    - Recall is relatively high, meaning the model identifies many actual purchase sessions.
    - Precision is lower, so some sessions predicted as purchases are actually non-purchases.
    - The F1-score balances precision and recall.
    - PR-AUC and ROC-AUC help evaluate the model's ability to distinguish between the two classes.
    """)

    st.info(
        f"These results were calculated using the saved Logistic Regression "
        f"pipeline and a decision threshold of {decision_threshold}."
    )
