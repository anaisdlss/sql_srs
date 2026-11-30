SELECT
    *,
    AVG(visiteurs_count) OVER (ORDER BY date) AS running_avg
FROM capteurs
