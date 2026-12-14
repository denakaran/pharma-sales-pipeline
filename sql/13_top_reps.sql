CREATE OR REPLACE TABLE reporting.top_reps AS
SELECT sales_rep,
       COUNT(*)                    AS orders,
       ROUND(SUM(total_amount), 2) AS revenue
FROM sales
GROUP BY sales_rep
ORDER BY revenue DESC
LIMIT 5;