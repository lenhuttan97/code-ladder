EXPLAIN QUERY PLAN SELECT city, COUNT(*) FROM customers GROUP BY city;
CREATE INDEX idx_customers_city ON customers (city);
EXPLAIN QUERY PLAN SELECT city, COUNT(*) FROM customers GROUP BY city;
