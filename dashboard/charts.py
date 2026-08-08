import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from .utils import format_currency, format_percent, get_month_order


def build_monthly_sales_trend(df: pd.DataFrame) -> go.Figure:
    monthly = (
        df.groupby(["Order Month Number", "Order Month"], sort=False)["Sales"]
        .sum()
        .reset_index()
    )
    monthly = monthly.sort_values("Order Month Number")
    fig = px.line(
        monthly,
        x="Order Month",
        y="Sales",
        markers=True,
        line_shape="spline",
        color_discrete_sequence=["#2563eb"],
        template="plotly_white",
    )
    fig.update_layout(
        title="Monthly Sales Trend",
        margin=dict(l=10, r=10, t=40, b=10),
        xaxis_title="Month",
        yaxis_title="Sales",
        hovermode="x unified",
    )
    return fig


def build_monthly_profit_trend(df: pd.DataFrame) -> go.Figure:
    monthly = (
        df.groupby(["Order Month Number", "Order Month"], sort=False)["Profit"]
        .sum()
        .reset_index()
    )
    monthly = monthly.sort_values("Order Month Number")
    fig = px.line(
        monthly,
        x="Order Month",
        y="Profit",
        markers=True,
        line_shape="spline",
        color_discrete_sequence=["#16a34a"],
        template="plotly_white",
    )
    fig.update_layout(
        title="Monthly Profit Trend",
        margin=dict(l=10, r=10, t=40, b=10),
        xaxis_title="Month",
        yaxis_title="Profit",
        hovermode="x unified",
    )
    return fig


def build_sales_by_category(df: pd.DataFrame) -> go.Figure:
    data = df.groupby("Category")["Sales"].sum().reset_index()
    fig = px.bar(
        data,
        x="Category",
        y="Sales",
        color="Category",
        color_discrete_sequence=px.colors.qualitative.Set2,
        template="plotly_white",
    )
    fig.update_layout(title="Sales by Category", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_profit_by_category(df: pd.DataFrame) -> go.Figure:
    data = df.groupby("Category")["Profit"].sum().reset_index()
    fig = px.bar(
        data,
        x="Category",
        y="Profit",
        color="Category",
        color_discrete_sequence=px.colors.qualitative.Set3,
        template="plotly_white",
    )
    fig.update_layout(title="Profit by Category", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_sales_by_segment(df: pd.DataFrame) -> go.Figure:
    data = df.groupby("Segment")["Sales"].sum().reset_index()
    fig = px.pie(data, names="Segment", values="Sales", hole=0.45, template="plotly_white")
    fig.update_layout(title="Sales by Segment", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_sales_by_region(df: pd.DataFrame) -> go.Figure:
    data = df.groupby("Region")["Sales"].sum().reset_index()
    fig = px.bar(
        data,
        x="Region",
        y="Sales",
        color="Region",
        color_discrete_sequence=px.colors.qualitative.Pastel,
        template="plotly_white",
    )
    fig.update_layout(title="Sales by Region", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_top_customers(df: pd.DataFrame) -> go.Figure:
    data = (
        df.groupby("Customer Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )
    fig = px.bar(
        data,
        x="Sales",
        y="Customer Name",
        orientation="h",
        color="Customer Name",
        template="plotly_white",
    )
    fig.update_layout(title="Top 10 Customers", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_top_products(df: pd.DataFrame) -> go.Figure:
    data = (
        df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )
    fig = px.bar(
        data,
        x="Sales",
        y="Product Name",
        orientation="h",
        color="Product Name",
        template="plotly_white",
    )
    fig.update_layout(title="Top 10 Products", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_top_states(df: pd.DataFrame) -> go.Figure:
    data = (
        df.groupby("State")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )
    fig = px.bar(
        data,
        x="State",
        y="Sales",
        color="State",
        template="plotly_white",
    )
    fig.update_layout(title="Top States", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_sales_profit_scatter(df: pd.DataFrame) -> go.Figure:
    fig = px.scatter(
        df,
        x="Sales",
        y="Profit",
        color="Category",
        hover_data=["Product Name", "Customer Name"],
        template="plotly_white",
    )
    fig.update_layout(title="Sales vs Profit Scatter", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_discount_profit_analysis(df: pd.DataFrame) -> go.Figure:
    fig = px.scatter(
        df,
        x="Discount",
        y="Profit",
        color="Category",
        size="Sales",
        hover_data=["Product Name"],
        template="plotly_white",
    )
    fig.update_layout(title="Discount vs Profit Analysis", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_heatmap(df: pd.DataFrame) -> go.Figure:
    pivot = df.pivot_table(index="Region", columns="Category", values="Sales", aggfunc="sum", fill_value=0)
    fig = px.imshow(pivot, text_auto=True, template="plotly_white")
    fig.update_layout(title="Sales Heatmap by Region and Category", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_treemap(df: pd.DataFrame) -> go.Figure:
    fig = px.treemap(
        df,
        path=["Category", "Sub-Category"],
        values="Sales",
        color="Profit",
        color_continuous_scale="Blues",
        template="plotly_white",
    )
    fig.update_layout(title="Sales Treemap", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_sunburst(df: pd.DataFrame) -> go.Figure:
    fig = px.sunburst(
        df,
        path=["Region", "Category", "Sub-Category"],
        values="Sales",
        color="Profit",
        color_continuous_scale="Viridis",
        template="plotly_white",
    )
    fig.update_layout(title="Sales Sunburst", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_pie_chart(df: pd.DataFrame) -> go.Figure:
    data = df.groupby("Ship Mode")["Sales"].sum().reset_index()
    fig = px.pie(data, names="Ship Mode", values="Sales", hole=0.45, template="plotly_white")
    fig.update_layout(title="Sales by Ship Mode", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_histogram(df: pd.DataFrame) -> go.Figure:
    fig = px.histogram(df, x="Discount", nbins=20, template="plotly_white")
    fig.update_layout(title="Discount Distribution", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_boxplot(df: pd.DataFrame) -> go.Figure:
    fig = px.box(df, x="Category", y="Profit", color="Category", template="plotly_white")
    fig.update_layout(title="Profit Box Plot by Category", margin=dict(l=10, r=10, t=40, b=10))
    return fig


def build_area_chart(df: pd.DataFrame) -> go.Figure:
    monthly = (
        df.groupby(["Order Month Number", "Order Month"], sort=False)["Sales"]
        .sum()
        .reset_index()
    )
    monthly = monthly.sort_values("Order Month Number")
    fig = px.area(
        monthly,
        x="Order Month",
        y="Sales",
        template="plotly_white",
    )
    fig.update_layout(title="Sales Area Chart", margin=dict(l=10, r=10, t=40, b=10))
    return fig
