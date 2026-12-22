UPDATE tasks SET done_at = '2026-03-02' WHERE list_id = 1;
SELECT l.name, COUNT(t.id) AS remaining
FROM lists AS l
LEFT JOIN tasks AS t ON t.list_id = l.id
WHERE l.user_id = 1 AND t.done_at IS NULL
GROUP BY l.id
ORDER BY l.name;
