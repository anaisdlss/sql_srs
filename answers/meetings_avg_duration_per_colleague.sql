WITH meetings_benjamin AS (
    SELECT
        meeting_id,
        rdf.person_name AS colleague,
        ldf.duration_minutes
    FROM meetings AS ldf
    INNER JOIN meetings AS rdf
    USING (meeting_id)
    WHERE ldf.person_name = 'Benjamin'
    AND rdf.person_name != 'Benjamin'
)

SELECT colleague, AVG(duration_minutes) AS avg_meeting_duration
FROM meetings_benjamin
GROUP BY colleague
