SELECT title, tags[1] AS first_tag, cardinality(tags) AS tag_count FROM posts ORDER BY id;
SELECT title FROM posts WHERE 'sql' = ANY (tags) ORDER BY id;
SELECT tag, count(*) FROM posts, unnest(tags) AS tag GROUP BY tag ORDER BY count(*) DESC, tag;
SELECT title, status FROM posts WHERE status >= 'review' ORDER BY status DESC;
