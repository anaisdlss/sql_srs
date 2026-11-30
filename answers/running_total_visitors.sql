SELECT
    *,
    SUM(visiteurs_count) OVER (ORDER BY date) AS running_total
FROM capteurs
