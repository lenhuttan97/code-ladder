UPDATE categories SET parent_id = 3 WHERE id = 1;

WITH RECURSIVE subtree(id, name) AS (
    SELECT id, name FROM categories WHERE id = 1
    UNION ALL
    SELECT categories.id, categories.name
    FROM categories
    JOIN subtree ON categories.parent_id = subtree.id
)
SELECT name FROM subtree LIMIT 9;
