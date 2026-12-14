CREATE OR REPLACE TABLE reporting.sales_by_region AS
SELECT s.region,
       r.manager,
       COUNT(*)                      AS orders,
       ROUND(SUM(s.total_amount), 2) AS revenue
FROM sales s
LEFT JOIN regions r USING (region)
GROUP BY s.region, r.manager
ORDER BY revenue DESC;