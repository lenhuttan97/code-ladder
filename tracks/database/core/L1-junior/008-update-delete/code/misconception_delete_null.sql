CREATE TABLE notes (id INTEGER PRIMARY KEY, content TEXT);
INSERT INTO notes (content) VALUES ('a'), (NULL);
DELETE FROM notes WHERE content = NULL;
SELECT COUNT(*) AS remaining FROM notes;
