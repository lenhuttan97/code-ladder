WITH RECURSIVE ancestors(id, name, parent_id, distance) AS (
    SELECT id, name, parent_id, 0
    FROM categories
    WHERE id = 3
    UNION ALL
    SELECT categories.id, categories.name, categories.parent_id, ancestors.distance + 1
    FROM categories
    JOIN ancestors ON categories.id = ancestors.parent_id
)
SELECT distance, name FROM ancestors ORDER BY distance;
