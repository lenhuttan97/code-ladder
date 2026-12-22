PREPARE save_note (uuid, int, text, text[], jsonb, int) AS
INSERT INTO notes (id, owner_id, title, tags, display, version)
VALUES ($1, $2, $3, $4, $5, $6)
ON CONFLICT (id) DO UPDATE
SET title = EXCLUDED.title, tags = EXCLUDED.tags,
    display = notes.display || EXCLUDED.display, version = EXCLUDED.version
WHERE notes.version < EXCLUDED.version AND notes.owner_id = EXCLUDED.owner_id
RETURNING title, version, display;

EXECUTE save_note('00000000-0000-0000-0000-000000000001', 1, 'Mua sữa và bánh', '{nhà}', '{"color": "đỏ"}', 2);
EXECUTE save_note('00000000-0000-0000-0000-000000000001', 1, 'Mua sữa và bánh', '{nhà}', '{"color": "đỏ"}', 2);
EXECUTE save_note('00000000-0000-0000-0000-000000000001', 2, 'Ghi chú của người khác', '{}', '{}', 9);
SELECT count(*) AS notes, max(title) FILTER (WHERE version = 2) AS title FROM notes;
