from __future__ import annotations

import pandas as pd


def validate_dataframe_not_empty(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Input dataframe is empty.")