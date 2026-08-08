-- Copy the CSV into the PostgreSQL table
-- Update the file path to your local environment before running.
COPY sales (
    row_id,
    order_id,
    order_date,
    ship_date,
    ship_mode,
    customer_id,
    customer_name,
    segment,
    country,
    city,
    state,
    postal_code,
    region,
    product_id,
    category,
    sub_category,
    product_name,
    sales,
    quantity,
    discount,
    profit,
    year_num,
    month_name,
    year,
    month
)
FROM '/Users/tejdeepredy/Documents/Sales-Analytics/data/sales_cleaned.csv'
WITH CSV HEADER;
