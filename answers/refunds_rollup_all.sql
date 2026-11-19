SELECT
    type_contrat,
    type_acte,
    groupe_age,
    sexe,
    annee,
    SUM(montant_rembourse) AS total_rembourse
FROM health_refunds
GROUP BY ROLLUP (type_contrat, type_acte, groupe_age, sexe, annee)
