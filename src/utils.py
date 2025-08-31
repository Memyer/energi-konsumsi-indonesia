"""Utility functions for the energy consumption analysis project."""
from __future__ import annotations
import pandas as pd

def percent_change(first: float, last: float) -> float:
    """Return percent change from first to last; handles division by zero.
    Examples
    --------
    >>> percent_change(100, 110)
    10.0
    >>> percent_change(0, 5)
    float('inf')
    """
    if first == 0:
        return float('inf') if last != 0 else 0.0
    return (last - first) / first * 100.0


def top_and_bottom(df: pd.DataFrame, value_col: str, name_col: str, top: int = 10):
    """Return top and bottom subset based on value_col.
    Returns tuple (top_df, bottom_df) sorted by value desc for top and asc for bottom.
    """
    sub = df[[name_col, value_col]].dropna()
    top_df = sub.sort_values(value_col, ascending=False).head(top)
    bottom_df = sub.sort_values(value_col, ascending=True).head(top)
    return top_df, bottom_df
