SELECT
    store_id,
    COALESCE(product_name, 'tous_produits') AS product_name,
    SUM(amount) AS sum_amount
FROM store_sales
GROUP BY
GROUPING SETS ((store_id, product_name), store_id)
