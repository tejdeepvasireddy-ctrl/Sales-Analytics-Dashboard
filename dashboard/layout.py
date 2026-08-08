from dash import dcc, html
from dash import dash_table
import dash_bootstrap_components as dbc

from .data_loader import build_filter_options
from .utils import get_timestamp


def build_layout(df, filters: dict | None = None):
    """Create the dashboard layout."""
    if filters is None:
        filters = build_filter_options(df)

    return html.Div(
        [
            html.Div(
                id="theme-wrapper",
                className="dashboard-shell light-theme",
                children=[
                    html.Div(
                        [
                            html.Img(src="/assets/logo.png", className="logo"),
                            html.Div(
                                [
                                    html.H1("Sales Analytics Dashboard", className="hero-title"),
                                    html.P(
                                        "Interactive sales performance monitoring with insights for revenue, profitability, and customers.",
                                        className="hero-subtitle",
                                    ),
                                ],
                                className="hero-copy",
                            ),
                            html.Div(
                                [
                                    html.Div(f"Current Date: {get_timestamp()}", className="hero-metric"),
                                    html.Div("Last Updated: Live", className="hero-metric"),
                                    dbc.Switch(
                                        id="theme-switch",
                                        label="Dark Mode",
                                        value=False,
                                        className="theme-switch",
                                    ),
                                ],
                                className="hero-side",
                            ),
                        ],
                        className="hero-card",
                    ),
                    html.Div(
                        [
                            html.H3("Interactive Filters", className="section-title"),
                            dbc.Row(
                                [
                                    dbc.Col(
                                        [
                                            html.Label("Category"),
                                            dcc.Dropdown(id="category-filter", options=filters["Category"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                    dbc.Col(
                                        [
                                            html.Label("Sub Category"),
                                            dcc.Dropdown(id="subcategory-filter", options=filters["Sub-Category"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                    dbc.Col(
                                        [
                                            html.Label("Region"),
                                            dcc.Dropdown(id="region-filter", options=filters["Region"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                    dbc.Col(
                                        [
                                            html.Label("State"),
                                            dcc.Dropdown(id="state-filter", options=filters["State"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                ],
                                className="filter-row",
                            ),
                            dbc.Row(
                                [
                                    dbc.Col(
                                        [
                                            html.Label("Segment"),
                                            dcc.Dropdown(id="segment-filter", options=filters["Segment"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                    dbc.Col(
                                        [
                                            html.Label("Year"),
                                            dcc.Dropdown(id="year-filter", options=filters["Year"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                    dbc.Col(
                                        [
                                            html.Label("Month"),
                                            dcc.Dropdown(id="month-filter", options=filters["Month"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                    dbc.Col(
                                        [
                                            html.Label("Ship Mode"),
                                            dcc.Dropdown(id="ship-mode-filter", options=filters["Ship Mode"], value="All", clearable=False),
                                        ],
                                        md=3,
                                    ),
                                ],
                                className="filter-row",
                            ),
                        ],
                        className="filter-card",
                    ),
                    html.Div(id="kpi-cards", className="kpi-grid"),
                    html.Div(
                        [
                            html.H3("Executive Insights", className="section-title"),
                            html.Div(id="insights-panel", className="insights-grid"),
                        ],
                        className="insights-card",
                    ),
                    html.Div(
                        [
                            html.Div(
                                [
                                    html.H3("Revenue & Performance", className="section-title"),
                                    dcc.Graph(id="sales-trend-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Profit Growth", className="section-title"),
                                    dcc.Graph(id="profit-trend-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales by Category", className="section-title"),
                                    dcc.Graph(id="sales-category-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Profit by Category", className="section-title"),
                                    dcc.Graph(id="profit-category-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales by Segment", className="section-title"),
                                    dcc.Graph(id="sales-segment-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales by Region", className="section-title"),
                                    dcc.Graph(id="sales-region-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Top Customers", className="section-title"),
                                    dcc.Graph(id="top-customers-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Top Products", className="section-title"),
                                    dcc.Graph(id="top-products-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Top States", className="section-title"),
                                    dcc.Graph(id="top-states-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales vs Profit", className="section-title"),
                                    dcc.Graph(id="sales-profit-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Discount vs Profit", className="section-title"),
                                    dcc.Graph(id="discount-profit-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales Heatmap", className="section-title"),
                                    dcc.Graph(id="heatmap-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales Treemap", className="section-title"),
                                    dcc.Graph(id="treemap-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales Sunburst", className="section-title"),
                                    dcc.Graph(id="sunburst-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Ship Mode Mix", className="section-title"),
                                    dcc.Graph(id="pie-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Discount Distribution", className="section-title"),
                                    dcc.Graph(id="histogram-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Profit Spread", className="section-title"),
                                    dcc.Graph(id="boxplot-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                            html.Div(
                                [
                                    html.H3("Sales Area", className="section-title"),
                                    dcc.Graph(id="area-chart", config={"displayModeBar": False}, className="chart-graph"),
                                ],
                                className="chart-card",
                            ),
                        ],
                        className="chart-grid",
                    ),
                    html.Div(
                        [
                            html.H3("Sales Detail Table", className="section-title"),
                            dash_table.DataTable(
                                id="data-table",
                                page_size=10,
                                sort_action="native",
                                filter_action="native",
                                export_format="csv",
                                style_table={"overflowX": "auto"},
                                style_cell={"textAlign": "left", "padding": "12px"},
                                style_header={"backgroundColor": "#f8fafc", "fontWeight": "600"},
                            ),
                        ],
                        className="table-card",
                    ),
                ],
            )
        ],
        className="app-shell",
    )
