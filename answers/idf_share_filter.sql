SELECT
    year,
    SUM(population) FILTER (WHERE region = 'IDF') AS idf,
    SUM(population) AS total_pop,
    idf / total_pop AS idf_pct
FROM population
GROUP BY year
