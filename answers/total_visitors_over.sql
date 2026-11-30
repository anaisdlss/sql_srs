SELECT
    *,
    SUM(visiteurs_count) OVER () AS total_visiteurs
FROM capteurs
