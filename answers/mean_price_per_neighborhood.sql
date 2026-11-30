SELECT neighborhood, AVG(price) AS mean_price
FROM ventes_immo
GROUP BY neighborhood
