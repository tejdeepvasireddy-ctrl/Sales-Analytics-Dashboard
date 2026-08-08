# Sales Analytics Dashboard

A polished, production-style sales analytics dashboard built with Python, Plotly Dash, and SQL. This project is designed as a strong portfolio piece for data analyst, data science, and analytics internship applications.

## Project Overview

The dashboard explores sales performance across categories, regions, customers, and product segments. It visualizes revenue, profitability, discount behavior, and monthly performance in an interactive interface suitable for executive review and portfolio presentation.

## Business Problem

Organizations need a fast way to monitor sales health, identify high-performing categories, and uncover operational issues such as weak regions or low-margin products. This dashboard makes those insights accessible through a clean and interactive interface.

## Objectives

- Monitor overall sales and profitability
- Evaluate performance by category, segment, and region
- Identify top customers and best-selling products
- Analyze monthly trends and discount impact
- Provide a polished dashboard experience for presentations and recruiting portfolios

## Technology Stack

- Python
- Plotly Dash
- Dash Bootstrap Components
- Pandas, NumPy
- Plotly Express and Graph Objects
- PostgreSQL and SQL
- Jupyter Notebook

## Architecture Diagram

```text
CSV Dataset
   ↓
Python Data Loader
   ↓
Dash Dashboard App
   ↓
Callbacks + Charts + Filters
   ↓
Interactive KPI Cards, Insights, Tables
```

## Dashboard Screenshots

Actual dashboard screenshots are included in the `images/` folder.

![Dashboard Overview](images/dashboard.png)

![Dashboard Overview 2](images/overview.png)

![Dashboard Charts](images/charts.png)

![Data Table](images/table.png)

## Dataset Information

The project uses the sales_cleaned.csv file in the data folder. It contains transactional sales records with fields such as order date, category, sub-category, region, state, segment, product name, sales, profit, discount, and quantity.

## Features

- Modern responsive dashboard layout
- KPI cards for revenue, profit, orders, customers, order value, discounts, quantity, and margin
- Interactive filters for category, sub-category, region, state, segment, year, month, and ship mode
- Multiple chart types including line, bar, pie, scatter, heatmap, treemap, sunburst, histogram, box plot, and area charts
- Executive insights panel
- Interactive data table with search, sorting, pagination, and CSV export
- Light and dark mode support
- Modular Python architecture

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the dashboard:

```bash
python dashboard/app.py
```

## Usage

Open the local Dash app in your browser at http://127.0.0.1:8050.

## SQL Queries

The SQL scripts in the sql folder include:

- Schema creation
- Data import logic
- Sales analysis
- Profit analysis
- Monthly analysis
- Customer analysis
- Region analysis
- Window function examples
- CTE examples
- View creation

## Future Improvements

- Add forecasting and anomaly detection
- Connect the dashboard to PostgreSQL directly
- Add authentication and user roles
- Export charts as PNG directly from the UI
- Add drill-down pages for products and customers

## Author

Tejdeep Reddy

## License

MIT License

