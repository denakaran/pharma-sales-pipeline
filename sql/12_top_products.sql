CREATE OR REPLACE TABLE reporting.top_products AS
SELECT product,
       SUM(quantity)               AS units,
       ROUND(SUM(total_amount), 2) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
LIMIT 5;