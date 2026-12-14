CREATE OR REPLACE TABLE reporting.sales_by_month AS
SELECT strftime(order_date, '%Y-%m') AS month,
       COUNT(*)                       AS orders,
       ROUND(SUM(total_amount), 2)    AS revenue
FROM sales
GROUP BY month
ORDER BY month;