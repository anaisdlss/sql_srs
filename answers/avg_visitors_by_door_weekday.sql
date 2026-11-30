SELECT
    *,
    AVG(visiteurs_count) OVER (
        PARTITION BY capteur_id, weekday
        ORDER BY date
    ) AS avg_visitors_weekday
FROM capteurs_two_doors
