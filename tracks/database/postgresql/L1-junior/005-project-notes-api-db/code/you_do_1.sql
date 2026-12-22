SELECT title FROM notes WHERE owner_id = 1 AND tags && '{nhà,sql}' ORDER BY title;
