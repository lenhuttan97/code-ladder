SELECT p.title, COUNT(c.id) AS comments
FROM posts AS p
LEFT JOIN comments AS c ON c.post_id = p.id
GROUP BY p.id
ORDER BY p.created_at DESC
LIMIT 10;

SELECT title FROM posts WHERE title LIKE '%hue%';
SELECT title FROM posts WHERE slug = 'Hoc-MySQL';
