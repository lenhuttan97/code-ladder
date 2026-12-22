SELECT attrs -> 'color' AS as_json, attrs ->> 'color' AS as_text FROM products WHERE id = 1;
SELECT name FROM products WHERE attrs @> '{"color": "nâu"}';
SELECT name FROM products WHERE attrs @> '{"tags": ["sql"]}';
SELECT name, (attrs #>> '{dim,width}')::int AS width FROM products ORDER BY id;
SELECT name FROM products WHERE (attrs ->> 'pages')::int > 300;
