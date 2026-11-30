SELECT
    customer_id,
    ls.order_id AS first_order,
    ls.date AS date_first_order,
    rs.order_id AS second_order,
    rs.date AS date_next_order
FROM df_sales AS ls
INNER JOIN df_sales AS rs
USING (customer_id)
WHERE ls.order_id != rs.order_id
AND rs.date - ls.date = 1
