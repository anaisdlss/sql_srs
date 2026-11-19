SELECT *
FROM order_client_left
LEFT JOIN df_products
USING (product_id)
