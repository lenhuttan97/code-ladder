UPDATE tasks SET done_at = '2026-03-02' WHERE id = 1;

UPDATE tasks
SET list_id = (SELECT id FROM lists WHERE user_id = 1 AND name = 'Nhà')
WHERE id = 4;

SELECT l.name, COUNT(t.id) AS remaining
FROM lists AS l
LEFT JOIN tasks AS t ON t.list_id = l.id AND t.done_at IS NULL
WHERE l.user_id = 1
GROUP BY l.id
ORDER BY l.name;
