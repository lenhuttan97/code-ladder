CREATE TABLE posts (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
);
CREATE TABLE tags (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE post_tags (
    post_id INTEGER NOT NULL REFERENCES posts (id),
    tag_id INTEGER NOT NULL REFERENCES tags (id),
    PRIMARY KEY (post_id, tag_id)
);
INSERT INTO posts VALUES (1, 'Học JOIN trong 10 phút'), (2, 'Cài Git');
INSERT INTO tags VALUES (1, 'sql'), (2, 'beginner');
INSERT INTO post_tags VALUES (1, 1), (1, 2), (2, 2);

SELECT posts.title
FROM post_tags
JOIN posts ON posts.id = post_tags.post_id
JOIN tags ON tags.id = post_tags.tag_id
WHERE tags.name = 'beginner'
ORDER BY posts.id;
