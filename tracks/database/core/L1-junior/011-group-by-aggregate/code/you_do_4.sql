SELECT COUNT(rating) AS rated, COUNT(*) - COUNT(rating) AS unrated FROM orders;
