WITH RECURSIVE subtree(id, name, depth, path) AS (
    SELECT id, name, 0, name
    FROM categories
    WHERE id = 1
    UNION ALL
    SELECT categories.id, categories.name, subtree.depth + 1,
           subtree.path || ' > ' || categories.name
    FROM categories
    JOIN subtree ON categories.parent_id = subtree.id
)
SELECT depth, path FROM subtree ORDER BY path;
