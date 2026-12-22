UPDATE posts SET tags = array_append(tags, 'web') WHERE id = 3;
UPDATE posts SET tags = array_remove(tags, 'beginner') WHERE id = 1;
ALTER TYPE post_status ADD VALUE 'archived' AFTER 'published';
UPDATE posts SET status = 'archived' WHERE id = 1;
SELECT id, status, tags FROM posts ORDER BY id;
