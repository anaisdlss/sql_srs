SELECT *
FROM fo_customer_stores
LEFT JOIN fo_store_products
USING (store_id)
