SELECT title FROM notes
WHERE owner_id = 1 AND status = 'active' AND tags @> '{sql}'
ORDER BY title;

SELECT tag, count(*) AS notes
FROM notes, unnest(tags) AS tag
WHERE owner_id = 1 AND status = 'active'
GROUP BY tag
ORDER BY notes DESC, tag;

SELECT title, COALESCE((display ->> 'pinned')::boolean, false) AS pinned
FROM notes
WHERE owner_id = 1
ORDER BY pinned DESC, title;
