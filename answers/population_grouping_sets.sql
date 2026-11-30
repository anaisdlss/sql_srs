SELECT
    year,
    COALESCE(region, 'pays') AS region,
    SUM(population) AS total_population
FROM population
GROUP BY
GROUPING SETS ((year, region), year)
