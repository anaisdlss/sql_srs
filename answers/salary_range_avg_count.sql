WITH salary_ranges AS (
    SELECT
        department,
        wage,
        CASE
            WHEN wage <= 50000 THEN 'Low'
            WHEN wage < 90000 THEN 'Medium'
            ELSE 'High'
        END AS salary_range
    FROM wages_ranges
)

SELECT
    department,
    salary_range,
    AVG(wage) AS average_salary,
    COUNT(*) AS nombre_personnes
FROM salary_ranges
GROUP BY department, salary_range
