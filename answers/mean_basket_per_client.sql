SELECT client, AVG(montant) AS mean_basket
FROM ventes
GROUP BY client
