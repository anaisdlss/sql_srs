SELECT client, AVG(montant) AS mean_basket
FROM ventes
GROUP BY client
HAVING mean_basket > (SELECT AVG(montant) FROM ventes)
