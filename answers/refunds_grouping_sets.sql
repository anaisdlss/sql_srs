SELECT
    type_contrat,
    type_acte,
    SUM(montant_rembourse) AS total_rembourse
FROM health_refunds
GROUP BY
GROUPING SETS (type_contrat, type_acte)
