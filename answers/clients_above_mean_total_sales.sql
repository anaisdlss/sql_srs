WITH sales_per_client AS (
    SELECT client, SUM(montant) AS total_sales
    FROM ventes
    GROUP BY client
),

mean_total_sales AS (
    SELECT AVG(total_sales) AS mean_sales
    FROM sales_per_client
)

SELECT client, total_sales
FROM sales_per_client
WHERE total_sales > (SELECT mean_sales FROM mean_total_sales)
