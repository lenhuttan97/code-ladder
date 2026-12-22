SELECT COUNT(t.done_at) * 100 / COUNT(*) AS done_percent
FROM tasks AS t
JOIN lists AS l ON l.id = t.list_id
WHERE l.user_id = 1;
