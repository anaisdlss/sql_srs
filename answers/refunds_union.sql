SELECT type_contrat AS typologie, SUM(montant_rembourse) AS total_rembourse
FROM health_refunds
GROUP BY type_contrat

UNION

SELECT type_acte AS typologie, SUM(montant_rembourse) AS total_rembourse
FROM health_refunds
GROUP BY type_acte
