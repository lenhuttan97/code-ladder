CREATE TYPE post_status AS ENUM ('draft', 'review', 'published');
CREATE TABLE posts (
    id int PRIMARY KEY,
    title text NOT NULL,
    status post_status NOT NULL DEFAULT 'draft',
    tags text[] NOT NULL DEFAULT '{}'
);
INSERT INTO posts VALUES
    (1, 'Học SQL', 'published', '{sql,beginner}'),
    (2, 'Index là gì', 'review', '{sql,performance}'),
    (3, 'Ghi chú', 'draft', '{}');
