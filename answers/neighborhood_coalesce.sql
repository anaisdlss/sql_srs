SELECT
    COALESCE(neighborhood, 'inconnu') AS neighborhood,
    AVG(price) AS mean_price
FROM ventes_immo
GROUP BY neighborhood
