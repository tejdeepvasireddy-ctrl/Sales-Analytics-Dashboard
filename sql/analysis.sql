-- Total Sales
SELECT SUM("Sales") AS total_sales
FROM sales;


-- Total Profit
SELECT SUM("Profit") AS total_profit
FROM sales;


-- Top 10 Products by Sales
SELECT 
    "Product Name",
    SUM("Sales") AS total_sales
FROM sales
GROUP BY "Product Name"
ORDER BY total_sales DESC
LIMIT 10;


-- Sales by Category
SELECT 
    "Category",
    SUM("Sales") AS category_sales
FROM sales
GROUP BY "Category"
ORDER BY category_sales DESC;


-- Monthly Sales Trend
SELECT
    "Month",
    SUM("Sales") AS monthly_sales
FROM sales
GROUP BY "Month"
ORDER BY "Month";


-- Top Customers
SELECT
    "Customer Name",
    SUM("Sales") AS customer_sales
FROM sales
GROUP BY "Customer Name"
ORDER BY customer_sales DESC
LIMIT 10;
