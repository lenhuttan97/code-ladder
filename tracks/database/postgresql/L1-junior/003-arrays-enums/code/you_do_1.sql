SELECT title FROM posts WHERE tags @> ARRAY['sql', 'performance'];
