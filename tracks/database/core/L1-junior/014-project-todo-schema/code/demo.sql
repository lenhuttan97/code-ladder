SELECT l.name, COUNT(t.id) AS remaining
FROM lists AS l
LEFT JOIN tasks AS t ON t.list_id = l.id AND t.done_at IS NULL
WHERE l.user_id = 1
GROUP BY l.id
ORDER BY l.name;

SELECT t.title, l.name AS list_name, t.due_on
FROM tasks AS t
JOIN lists AS l ON l.id = t.list_id
WHERE l.user_id = 1 AND t.done_at IS NULL AND t.due_on <= '2026-03-04'
ORDER BY t.due_on;
