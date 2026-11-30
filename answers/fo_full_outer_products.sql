SELECT *
FROM fo_stores_and_products
FULL OUTER JOIN fo_products
USING (product_id)
