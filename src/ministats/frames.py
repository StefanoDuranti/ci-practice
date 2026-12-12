import pandas as pd


def rolling_mean(values: list[float], window: int) -> list[float]:
    return pd.Series(values).rolling(window).mean().dropna().tolist()
