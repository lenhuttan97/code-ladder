WITH RECURSIVE roots(id, root_name) AS (
    SELECT id, name FROM categories WHERE parent_id IS NULL
    UNION ALL
    SELECT categories.id, roots.root_name
    FROM categories
    JOIN roots ON categories.parent_id = roots.id
)
SELECT root_name, COUNT(*) AS category_count
FROM roots
GROUP BY root_name
ORDER BY category_count DESC;
