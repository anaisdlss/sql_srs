WITH total_sales AS (
    SELECT store_id, SUM(amount) AS total_sales
    FROM store_sales
    GROUP BY store_id
),

redbull_sales AS (
    SELECT store_id, SUM(amount) AS redbull_amount
    FROM store_sales
    WHERE product_name = 'redbull'
    GROUP BY store_id
)

SELECT
    store_id,
    redbull_amount,
    total_sales,
    redbull_amount / total_sales AS redbull_pct
FROM redbull_sales
INNER JOIN total_sales
USING (store_id)
