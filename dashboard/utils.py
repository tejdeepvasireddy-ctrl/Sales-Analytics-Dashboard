from datetime import datetime

import numpy as np
import pandas as pd


def format_currency(value: float) -> str:
    """Format a numeric value as currency."""
    return f"${value:,.0f}" if not pd.isna(value) else "$0"


def format_number(value: float) -> str:
    """Format a numeric value with thousands separators."""
    return f"{value:,.0f}" if not pd.isna(value) else "0"


def format_percent(value: float) -> str:
    """Format a ratio as a percentage."""
    return f"{value * 100:,.1f}%" if not pd.isna(value) else "0.0%"


def get_month_order() -> list[str]:
    """Return months in calendar order."""
    return [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]


def get_timestamp() -> str:
    """Return the current timestamp for the dashboard header."""
    return datetime.now().strftime("%d %b %Y")


def safe_ratio(numerator: float, denominator: float) -> float:
    """Avoid division by zero in ratio calculations."""
    if denominator in (0, None, np.nan):
        return 0.0
    return numerator / denominator
