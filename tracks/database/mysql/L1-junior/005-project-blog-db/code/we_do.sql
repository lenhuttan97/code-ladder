INSERT INTO daily_views VALUES (1, '2026-03-02', 40), (1, '2026-03-05', 60), (1, '2026-02-20', 900);

SELECT p.title, COALESCE(SUM(v.views), 0) AS week_views
FROM posts AS p
LEFT JOIN daily_views AS v
    ON v.post_id = p.id AND v.day BETWEEN '2026-03-01' AND '2026-03-07'
GROUP BY p.id
ORDER BY week_views DESC;
