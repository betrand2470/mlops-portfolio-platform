from __future__ import annotations

import pandas as pd


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    processed = df.copy()

    processed["TotalCharges"] = pd.to_numeric(
        processed["TotalCharges"], errors="coerce"
    )
    processed["TotalCharges"] = processed["TotalCharges"].fillna(
        processed["MonthlyCharges"] * processed["tenure"]
    )

    processed["Churn"] = processed["Churn"].map({"Yes": 1, "No": 0})

    categorical_cols = processed.select_dtypes(include=["object"]).columns.tolist()

    if "customerID" in categorical_cols:
        categorical_cols.remove("customerID")
    if "Churn" in categorical_cols:
        categorical_cols.remove("Churn")

    processed = pd.get_dummies(
        processed,
        columns=categorical_cols,
        drop_first=True,
    )

    if "customerID" in processed.columns:
        processed = processed.drop(columns=["customerID"])

    return processed