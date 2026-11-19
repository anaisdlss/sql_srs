SELECT
    meeting_id,
    rdf.person_name AS colleague,
    ldf.duration_minutes
FROM meetings AS ldf
INNER JOIN meetings AS rdf
USING (meeting_id)
WHERE ldf.person_name = 'Benjamin'
AND rdf.person_name != 'Benjamin'
