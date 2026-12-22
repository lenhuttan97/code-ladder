SELECT id, COALESCE((attrs ->> 'pages')::int > 0, true) AS valid FROM products ORDER BY id;
