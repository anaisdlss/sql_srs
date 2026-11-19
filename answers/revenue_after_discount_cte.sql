WITH revenues AS (
    SELECT
        discount_code,
        CASE
            WHEN discount_code = 'DISCOUNT10' THEN quantity * price_per_unit * 0.9
            WHEN discount_code = 'DISCOUNT20' THEN quantity * price_per_unit * 0.8
            ELSE quantity * price_per_unit
        END AS total_revenue
    FROM orders_discount
)

SELECT discount_code, SUM(total_revenue) AS total_revenue
FROM revenues
GROUP BY discount_code
