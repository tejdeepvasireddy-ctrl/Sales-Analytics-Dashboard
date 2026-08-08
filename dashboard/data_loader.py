from pathlib import Path

import numpy as np
import pandas as pd

from .utils import get_month_order

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sales_cleaned.csv"


def load_sales_data(path: Path | str = DATA_PATH) -> pd.DataFrame:
    """Load and clean the sales dataset for the dashboard."""
    df = pd.read_csv(path)
    df = df.copy()

    for date_col in ["Order Date", "Ship Date"]:
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

    if "Order Date" in df.columns:
        df["Order Year"] = df["Order Date"].dt.year
        df["Order Month"] = df["Order Date"].dt.month_name()
        df["Order Month Number"] = df["Order Date"].dt.month
        df["Order Month Short"] = df["Order Date"].dt.strftime("%b")

    numeric_columns = ["Sales", "Quantity", "Discount", "Profit"]
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    df["Profit Margin"] = np.where(
        df["Sales"] == 0,
        0.0,
        df["Profit"] / df["Sales"],
    )

    df["Order Date"] = df["Order Date"].fillna(pd.Timestamp("2000-01-01"))
    df = df.sort_values("Order Date").reset_index(drop=True)
    return df


def build_filter_options(df: pd.DataFrame) -> dict[str, list[dict[str, str]]]:
    """Build dropdown options used by the dashboard filters."""
    options = {}
    categorical_columns = [
        "Category",
        "Sub-Category",
        "Region",
        "State",
        "Segment",
        "Ship Mode",
    ]

    for column in categorical_columns:
        values = sorted(df[column].dropna().astype(str).unique().tolist()) if column in df.columns else []
        options[column] = [{"label": "All", "value": "All"}] + [
            {"label": value, "value": value} for value in values
        ]

    year_values = sorted(df["Year"].dropna().astype(int).unique().tolist()) if "Year" in df.columns else []
    options["Year"] = [{"label": "All", "value": "All"}] + [
        {"label": str(year), "value": year} for year in year_values
    ]

    month_values = get_month_order()
    options["Month"] = [{"label": "All", "value": "All"}] + [
        {"label": month, "value": month} for month in month_values
    ]

    return options


def filter_data(
    df: pd.DataFrame,
    category: str | None = None,
    subcategory: str | None = None,
    region: str | None = None,
    state: str | None = None,
    segment: str | None = None,
    year: int | str | None = None,
    month: str | None = None,
    ship_mode: str | None = None,
) -> pd.DataFrame:
    """Filter the dataframe using the dashboard controls."""
    filtered = df.copy()

    if category and category != "All":
        filtered = filtered[filtered["Category"] == category]
    if subcategory and subcategory != "All":
        filtered = filtered[filtered["Sub-Category"] == subcategory]
    if region and region != "All":
        filtered = filtered[filtered["Region"] == region]
    if state and state != "All":
        filtered = filtered[filtered["State"] == state]
    if segment and segment != "All":
        filtered = filtered[filtered["Segment"] == segment]
    if year and year != "All":
        filtered = filtered[filtered["Year"] == int(year)]
    if month and month != "All":
        filtered = filtered[filtered["Month"] == month]
    if ship_mode and ship_mode != "All":
        filtered = filtered[filtered["Ship Mode"] == ship_mode]

    return filtered
