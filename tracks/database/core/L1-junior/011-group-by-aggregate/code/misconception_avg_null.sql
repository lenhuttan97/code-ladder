SELECT AVG(rating) AS skip_null, AVG(COALESCE(rating, 0)) AS null_as_zero FROM orders;
