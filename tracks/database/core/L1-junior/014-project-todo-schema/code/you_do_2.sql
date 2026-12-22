SELECT l.name
FROM lists AS l
WHERE NOT EXISTS (SELECT 1 FROM tasks AS t WHERE t.list_id = l.id AND t.done_at IS NULL);
