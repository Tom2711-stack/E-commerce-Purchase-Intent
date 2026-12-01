
# System Architecture

This diagram shows how the main components of the purchase-intent prediction system work together.

```mermaid
flowchart TD
    A["E-commerce Dataset (CSV)"] --> B["Data Loading and Preprocessing"]
    B -> C["Feature Engineering"]
    C -> D["Model Training and Evaluation"]
    D -> E["Saved Model and Threshold"]
    D -> F["SHAP Explanation Artifacts"]
    D -> G["LIME Offline Model Analysis"]
    D -> H["FastAPI Prediction Service"]
    F -> H

    H -> I["Streamlit Dashboard"]
    I -> J["Live Session Scoring"]
    I -> K["Funnel and Cohort Analytics"]
    I -> L["Model Comparison"]
    I -> M["Explainability"]
    I -> N["Performance Metrics"]

    O["Docker Compose"] -> H
    O -> I

    P["Github Actions"] --> Q["Formatting, Linting, Tests and Docker Build"]
```
