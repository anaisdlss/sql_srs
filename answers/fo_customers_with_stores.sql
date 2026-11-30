SELECT *
FROM fo_customers
LEFT JOIN fo_stores
USING (customer_id)
