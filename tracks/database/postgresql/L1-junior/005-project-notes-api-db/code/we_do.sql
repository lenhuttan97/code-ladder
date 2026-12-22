UPDATE notes SET status = 'archived', version = version + 1
WHERE id = '00000000-0000-0000-0000-000000000002' AND owner_id = 1
RETURNING title;

UPDATE notes SET tags = array_replace(tags, 'nhà', 'gia đình')
WHERE owner_id = 1 AND tags @> '{nhà}'
RETURNING title, tags;
