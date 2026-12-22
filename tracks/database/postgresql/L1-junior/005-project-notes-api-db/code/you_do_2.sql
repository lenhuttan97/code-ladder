INSERT INTO notes (id, owner_id, title, tags, version)
SELECT gen_random_uuid(), 1, 'Ghi chú ' || n, ARRAY['nhãn ' || n], 1 FROM generate_series(1, 20000) AS n;
ANALYZE notes;
EXPLAIN (COSTS off) SELECT title FROM notes WHERE tags @> '{nhãn 77}';
