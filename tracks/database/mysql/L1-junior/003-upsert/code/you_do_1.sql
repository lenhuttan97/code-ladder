CREATE TABLE page_views (page VARCHAR(100) PRIMARY KEY, views INT NOT NULL);
INSERT INTO page_views VALUES ('/home', 1) AS new ON DUPLICATE KEY UPDATE views = page_views.views + new.views;
INSERT INTO page_views VALUES ('/home', 1) AS new ON DUPLICATE KEY UPDATE views = page_views.views + new.views;
INSERT INTO page_views VALUES ('/home', 1) AS new ON DUPLICATE KEY UPDATE views = page_views.views + new.views;
SELECT * FROM page_views;
