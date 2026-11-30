SELECT
    *,
    ROW_NUMBER() OVER (
        PARTITION BY sex
        ORDER BY wage DESC, name
    ) AS ranking
FROM wages_ranking
