
# Prediction Workflow

This diagram explains how a visitor session moves through the purchase-intent prediction system.

```mermaid
flowchart TD
    A["Visitor Session Data"] --> B["Input Validation"]
    B -> C["Feature Engineering"]
    C -> D["Saved Preprocessing Pipeline"]
    D -> E["Logistic Regression Model"]
    E -> F["Purchase Probability"]
    F -> G["Apply Decision Threshold"]
    G -> H["Predicted Class"]
    E -> I["SHAP Explanation"]
    H -> J["FastAPI Response"]
    I -> J
    J -> K["Streamlit Dashboard"]
    K -> L["Display Prediction and Explanation"]
    
    M["LIME Explanation"] -.-> N["Offline Model Analysis"]
```
