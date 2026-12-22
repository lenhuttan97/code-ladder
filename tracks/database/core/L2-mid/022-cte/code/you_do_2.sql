WITH RECURSIVE days(day) AS (
    SELECT '2026-02-26'
    UNION ALL
    SELECT date(day, '+1 day') FROM days WHERE day < '2026-03-02'
)
SELECT day FROM days;
