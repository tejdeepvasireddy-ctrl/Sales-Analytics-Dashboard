-- Sales analysis
SELECT SUM(sales) AS total_sales
FROM sales;

-- Profit analysis
SELECT SUM(profit) AS total_profit
FROM sales;

-- Monthly analysis
SELECT month, SUM(sales) AS monthly_sales, SUM(profit) AS monthly_profit
FROM sales
GROUP BY month
ORDER BY month;

-- Customer analysis
SELECT customer_name, SUM(sales) AS total_sales
FROM sales
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;

-- Region analysis
SELECT region, SUM(sales) AS total_sales, SUM(profit) AS total_profit
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

-- Window functions
SELECT customer_name, sales,
       RANK() OVER (ORDER BY sales DESC) AS sales_rank
FROM sales
LIMIT 20;

-- CTEs
WITH monthly_summary AS (
    SELECT month, SUM(sales) AS monthly_sales
    FROM sales
    GROUP BY month
)
SELECT month, monthly_sales
FROM monthly_summary
ORDER BY monthly_sales DESC;

-- Views
CREATE OR REPLACE VIEW sales_summary AS
SELECT category, region, SUM(sales) AS total_sales, SUM(profit) AS total_profit
FROM sales
GROUP BY category, region;
