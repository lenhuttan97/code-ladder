INSERT INTO tags (name) VALUES ('SQL'), ('học') AS new ON DUPLICATE KEY UPDATE id = tags.id;
INSERT INTO tags (name) VALUES ('sql') AS new ON DUPLICATE KEY UPDATE id = tags.id;
INSERT IGNORE INTO post_tags SELECT 1, id FROM tags WHERE name IN ('sql', 'học');
INSERT IGNORE INTO post_tags SELECT 1, id FROM tags WHERE name IN ('sql', 'học');
SELECT p.title, GROUP_CONCAT(t.name ORDER BY t.name) AS tags
FROM posts AS p
JOIN post_tags AS pt ON pt.post_id = p.id
JOIN tags AS t ON t.id = pt.tag_id
GROUP BY p.id;

INSERT INTO daily_views VALUES (1, '2026-03-02', 1) AS new ON DUPLICATE KEY UPDATE views = daily_views.views + new.views;
INSERT INTO daily_views VALUES (1, '2026-03-02', 1) AS new ON DUPLICATE KEY UPDATE views = daily_views.views + new.views;
SELECT * FROM daily_views;
