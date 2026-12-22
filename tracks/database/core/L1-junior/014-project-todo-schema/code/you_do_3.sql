CREATE TABLE tags (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE task_tags (
    task_id INTEGER NOT NULL REFERENCES tasks (id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags (id) ON DELETE CASCADE,
    PRIMARY KEY (task_id, tag_id)
);
INSERT INTO tags (id, name) VALUES (1, 'gấp');
INSERT INTO task_tags (task_id, tag_id) VALUES (1, 1), (3, 1);
SELECT t.title
FROM tasks AS t
JOIN task_tags AS tt ON tt.task_id = t.id
JOIN tags ON tags.id = tt.tag_id
WHERE tags.name = 'gấp'
ORDER BY t.id;
