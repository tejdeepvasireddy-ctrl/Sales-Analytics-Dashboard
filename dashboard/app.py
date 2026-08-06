import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd


app = dash.Dash(__name__)


# =====================
# Load Data
# =====================

df = pd.read_csv("../data/sales_cleaned.csv")


# =====================
# Functions
# =====================

def create_charts(data):

    monthly = (
        data.groupby("Month")["Sales"]
        .sum()
        .reset_index()
    )

    monthly_fig = px.line(
        monthly,
        x="Month",
        y="Sales",
        title="Monthly Sales Trend"
    )


    category = (
        data.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    category_fig = px.bar(
        category,
        x="Category",
        y="Sales",
        title="Sales by Category"
    )


    segment = (
        data.groupby("Segment")["Sales"]
        .sum()
        .reset_index()
    )

    segment_fig = px.pie(
        segment,
        names="Segment",
        values="Sales",
        title="Sales by Segment"
    )


    products = (
        data.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    product_fig = px.bar(
        products,
        x="Sales",
        y="Product Name",
        orientation="h",
        title="Top 10 Products"
    )


    customers = (
        data.groupby("Customer Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    customer_fig = px.bar(
        customers,
        x="Sales",
        y="Customer Name",
        orientation="h",
        title="Top 10 Customers"
    )


    region = (
        data.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    region_fig = px.bar(
        region,
        x="Region",
        y="Sales",
        title="Sales by Region"
    )


    profit = (
        data.groupby("Category")["Profit"]
        .sum()
        .reset_index()
    )

    profit_fig = px.bar(
        profit,
        x="Category",
        y="Profit",
        title="Profit by Category"
    )


    return (
        monthly_fig,
        category_fig,
        segment_fig,
        product_fig,
        customer_fig,
        region_fig,
        profit_fig
    )


(
monthly_fig,
category_fig,
segment_fig,
product_fig,
customer_fig,
region_fig,
profit_fig
) = create_charts(df)



# =====================
# Dashboard Layout
# =====================

app.layout = html.Div([


    html.H1(
        "Sales Analytics Dashboard"
    ),


    # Filters

    html.Div([

        html.Label("Category"),

        dcc.Dropdown(
            id="category_filter",
            options=[
                {
                    "label":x,
                    "value":x
                }
                for x in df["Category"].unique()
            ],
            value=df["Category"].unique()[0]
        ),


        html.Label("Region"),

        dcc.Dropdown(
            id="region_filter",
            options=[
                {
                    "label":x,
                    "value":x
                }
                for x in df["Region"].unique()
            ],
            value=df["Region"].unique()[0]
        ),


        html.Label("Segment"),

        dcc.Dropdown(
            id="segment_filter",
            options=[
                {
                    "label":x,
                    "value":x
                }
                for x in df["Segment"].unique()
            ],
            value=df["Segment"].unique()[0]
        )

    ],
    className="filter"),



    # KPI Cards

    html.Div([


        html.Div([
            html.H3("Total Sales"),
            html.H2(f"${df['Sales'].sum():,.0f}")
        ],className="card"),


        html.Div([
            html.H3("Profit"),
            html.H2(f"${df['Profit'].sum():,.0f}")
        ],className="card"),


        html.Div([
            html.H3("Orders"),
            html.H2(f"{len(df):,}")
        ],className="card"),


        html.Div([
            html.H3("Quantity"),
            html.H2(f"{df['Quantity'].sum():,}")
        ],className="card")


    ],
    className="card-container"),



    html.Div([
        dcc.Graph(
            id="monthly_chart",
            figure=monthly_fig
        )
    ],
    className="chart"),



    html.Div([

        html.Div([
            dcc.Graph(
                id="category_chart",
                figure=category_fig
            )
        ],className="chart"),


        html.Div([
            dcc.Graph(
                figure=segment_fig
            )
        ],className="chart")

    ],
    className="row"),



    html.Div([

        html.Div([
            dcc.Graph(
                figure=product_fig
            )
        ],className="chart"),


        html.Div([
            dcc.Graph(
                figure=customer_fig
            )
        ],className="chart")

    ],
    className="row"),



    html.Div([

        html.Div([
            dcc.Graph(
                figure=region_fig
            )
        ],className="chart"),


        html.Div([
            dcc.Graph(
                figure=profit_fig
            )
        ],className="chart")

    ],
    className="row")

])



# =====================
# Callbacks
# =====================

@app.callback(

    Output("monthly_chart","figure"),
    Output("category_chart","figure"),

    Input("category_filter","value"),
    Input("region_filter","value"),
    Input("segment_filter","value")

)

def update_dashboard(category,region,segment):


    filtered = df[

        (df["Category"]==category) &
        (df["Region"]==region) &
        (df["Segment"]==segment)

    ]


    monthly = (
        filtered.groupby("Month")["Sales"]
        .sum()
        .reset_index()
    )


    monthly_fig = px.line(
        monthly,
        x="Month",
        y="Sales",
        title="Filtered Monthly Sales"
    )


    category = (
        filtered.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )


    category_fig = px.bar(
        category,
        x="Category",
        y="Sales",
        title="Filtered Category Sales"
    )


    return monthly_fig, category_fig



if __name__ == "__main__":
    app.run(debug=True)
