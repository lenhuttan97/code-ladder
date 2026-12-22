CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    status TEXT NOT NULL,
    created_on TEXT NOT NULL
);

WITH RECURSIVE numbers(n) AS (
    SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 100000
)
INSERT INTO orders
SELECT n,
       n % 5000 + 1,
       CASE WHEN n % 100 = 0 THEN 'pending' ELSE 'done' END,
       date('2026-01-01', '+' || (n % 300) || ' days')
FROM numbers;
