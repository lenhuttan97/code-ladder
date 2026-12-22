CREATE TABLE page_views (page text PRIMARY KEY, views int NOT NULL);
INSERT INTO page_views VALUES ('/home', 1) ON CONFLICT (page) DO UPDATE SET views = page_views.views + 1;
INSERT INTO page_views VALUES ('/home', 1) ON CONFLICT (page) DO UPDATE SET views = page_views.views + 1;
INSERT INTO page_views VALUES ('/home', 1) ON CONFLICT (page) DO UPDATE SET views = page_views.views + 1;
SELECT * FROM page_views;
