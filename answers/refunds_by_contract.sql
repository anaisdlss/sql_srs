SELECT type_contrat, SUM(montant_rembourse) AS total_rembourse
FROM health_refunds
GROUP BY type_contrat
