from dash import Dash, Input, Output, html
import pandas as pd

from .charts import (
    build_area_chart,
    build_boxplot,
    build_discount_profit_analysis,
    build_heatmap,
    build_histogram,
    build_monthly_profit_trend,
    build_monthly_sales_trend,
    build_pie_chart,
    build_profit_by_category,
    build_sales_by_category,
    build_sales_by_region,
    build_sales_by_segment,
    build_sales_profit_scatter,
    build_sunburst,
    build_top_customers,
    build_top_products,
    build_top_states,
    build_treemap,
)
from .data_loader import filter_data
from .utils import format_currency, format_number, format_percent, safe_ratio


def register_callbacks(app: Dash, df: pd.DataFrame) -> None:
    """Register the dashboard callbacks."""

    def build_kpi_cards(filtered: pd.DataFrame) -> list:
        total_sales = filtered["Sales"].sum()
        total_profit = filtered["Profit"].sum()
        total_orders = filtered.shape[0]
        total_customers = filtered["Customer Name"].nunique()
        avg_order_value = safe_ratio(total_sales, total_orders)
        avg_discount = filtered["Discount"].mean() if not filtered.empty else 0.0
        total_quantity = filtered["Quantity"].sum()
        profit_margin = safe_ratio(total_profit, total_sales)

        cards = [
            {"title": "Total Sales", "value": format_currency(total_sales), "indicator": "Revenue", "positive": True},
            {"title": "Total Profit", "value": format_currency(total_profit), "indicator": "Performance", "positive": total_profit >= 0},
            {"title": "Total Orders", "value": format_number(total_orders), "indicator": "Transactions", "positive": True},
            {"title": "Total Customers", "value": format_number(total_customers), "indicator": "Clients", "positive": True},
            {"title": "Average Order Value", "value": format_currency(avg_order_value), "indicator": "Avg Basket", "positive": True},
            {"title": "Average Discount", "value": format_percent(avg_discount), "indicator": "Pricing", "positive": False},
            {"title": "Total Quantity Sold", "value": format_number(total_quantity), "indicator": "Units", "positive": True},
            {"title": "Profit Margin %", "value": format_percent(profit_margin), "indicator": "Efficiency", "positive": profit_margin >= 0.1},
        ]

        return [
            html.Div(
                [
                    html.Div(card["title"], className="kpi-title"),
                    html.Div(card["value"], className="kpi-value"),
                    html.Div(card["indicator"], className="kpi-indicator"),
                ],
                className="kpi-card",
            )
            for card in cards
        ]

    def build_insights(filtered: pd.DataFrame) -> list:
        if filtered.empty:
            return [html.Div("No data available for the selected filters.", className="insight-card")]

        revenue_category = (
            filtered.groupby("Category")["Sales"].sum().sort_values(ascending=False).head(1).index[0]
        )
        profitable_category = (
            filtered.groupby("Category")["Profit"].sum().sort_values(ascending=False).head(1).index[0]
        )
        top_product = (
            filtered.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(1).index[0]
        )
        top_customer = (
            filtered.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(1).index[0]
        )
        worst_region = (
            filtered.groupby("Region")["Profit"].sum().sort_values(ascending=True).head(1).index[0]
        )
        high_discount_category = (
            filtered.groupby("Category")["Discount"].mean().sort_values(ascending=False).head(1).index[0]
        )
        avg_monthly_revenue = filtered.groupby("Order Month", sort=False)["Sales"].mean().mean()

        insights = [
            {"title": "Highest Revenue Category", "value": revenue_category},
            {"title": "Most Profitable Category", "value": profitable_category},
            {"title": "Highest Selling Product", "value": top_product},
            {"title": "Top Customer", "value": top_customer},
            {"title": "Worst Performing Region", "value": worst_region},
            {"title": "Highest Discount Category", "value": high_discount_category},
            {"title": "Average Monthly Revenue", "value": format_currency(avg_monthly_revenue)},
        ]

        return [
            html.Div(
                [
                    html.Div(item["title"], className="insight-title"),
                    html.Div(item["value"], className="insight-value"),
                ],
                className="insight-card",
            )
            for item in insights
        ]

    @app.callback(
        [
            Output("kpi-cards", "children"),
            Output("insights-panel", "children"),
            Output("sales-trend-chart", "figure"),
            Output("profit-trend-chart", "figure"),
            Output("sales-category-chart", "figure"),
            Output("profit-category-chart", "figure"),
            Output("sales-segment-chart", "figure"),
            Output("sales-region-chart", "figure"),
            Output("top-customers-chart", "figure"),
            Output("top-products-chart", "figure"),
            Output("top-states-chart", "figure"),
            Output("sales-profit-chart", "figure"),
            Output("discount-profit-chart", "figure"),
            Output("heatmap-chart", "figure"),
            Output("treemap-chart", "figure"),
            Output("sunburst-chart", "figure"),
            Output("pie-chart", "figure"),
            Output("histogram-chart", "figure"),
            Output("boxplot-chart", "figure"),
            Output("area-chart", "figure"),
            Output("data-table", "data"),
            Output("data-table", "columns"),
            Output("theme-wrapper", "className"),
        ],
        [
            Input("theme-switch", "value"),
            Input("category-filter", "value"),
            Input("subcategory-filter", "value"),
            Input("region-filter", "value"),
            Input("state-filter", "value"),
            Input("segment-filter", "value"),
            Input("year-filter", "value"),
            Input("month-filter", "value"),
            Input("ship-mode-filter", "value"),
        ],
    )
    def update_dashboard(
        theme_value,
        category,
        subcategory,
        region,
        state,
        segment,
        year,
        month,
        ship_mode,
    ):
        filtered = filter_data(
            df,
            category=category,
            subcategory=subcategory,
            region=region,
            state=state,
            segment=segment,
            year=year,
            month=month,
            ship_mode=ship_mode,
        )

        kpi_cards = build_kpi_cards(filtered)
        insights = build_insights(filtered)

        figures = [
            build_monthly_sales_trend(filtered),
            build_monthly_profit_trend(filtered),
            build_sales_by_category(filtered),
            build_profit_by_category(filtered),
            build_sales_by_segment(filtered),
            build_sales_by_region(filtered),
            build_top_customers(filtered),
            build_top_products(filtered),
            build_top_states(filtered),
            build_sales_profit_scatter(filtered),
            build_discount_profit_analysis(filtered),
            build_heatmap(filtered),
            build_treemap(filtered),
            build_sunburst(filtered),
            build_pie_chart(filtered),
            build_histogram(filtered),
            build_boxplot(filtered),
            build_area_chart(filtered),
        ]

        table_data = filtered[[
            "Order ID",
            "Customer Name",
            "Region",
            "Category",
            "Sub-Category",
            "Product Name",
            "Sales",
            "Profit",
            "Discount",
            "Quantity",
            "Order Date",
        ]].copy()
        table_data = table_data.sort_values("Sales", ascending=False).head(150)
        table_data["Order Date"] = table_data["Order Date"].dt.strftime("%Y-%m-%d")
        table_data = table_data.to_dict("records")
        columns = [{"name": column, "id": column} for column in [
            "Order ID",
            "Customer Name",
            "Region",
            "Category",
            "Sub-Category",
            "Product Name",
            "Sales",
            "Profit",
            "Discount",
            "Quantity",
            "Order Date",
        ]]

        theme_class = "dashboard-shell dark-theme" if theme_value else "dashboard-shell light-theme"
        return [
            kpi_cards,
            insights,
            *figures,
            table_data,
            columns,
            theme_class,
        ]
