import pandas as pd

from mlops_platform.features.build_features import build_features


def test_build_features():
    df = pd.DataFrame(
        {
            "customerID": ["1"],
            "tenure": [12],
            "MonthlyCharges": [70.5],
            "TotalCharges": [" "],
            "Contract": ["Month-to-month"],
            "Churn": ["Yes"],
        }
    )

    result = build_features(df)

    assert "customerID" not in result.columns
    assert "Churn" in result.columns
    assert result["Churn"].iloc[0] == 1