CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    status TEXT NOT NULL,
    created_on TEXT NOT NULL,
    total INTEGER NOT NULL
);

WITH RECURSIVE numbers(n) AS (
    SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 1000
)
INSERT INTO customers
SELECT n, 'Customer ' || n, CASE WHEN n % 50 = 0 THEN 'Hue' ELSE 'Hanoi' END FROM numbers;

WITH RECURSIVE numbers(n) AS (
    SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 20000
)
INSERT INTO orders
SELECT n,
       n % 1000 + 1,
       CASE WHEN n % 100 = 0 THEN 'pending' ELSE 'done' END,
       date('2026-01-01', '+' || (n % 300) || ' days'),
       n % 90 + 10
FROM numbers;
