SELECT
    *,
    ROW_NUMBER() OVER (
        PARTITION BY department
        ORDER BY wage DESC, name
    ) AS ranking
FROM wages_ranking
