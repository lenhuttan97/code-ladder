CREATE VIEW orders_of_customers AS SELECT id, customer_id, status FROM orders;

EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;
EXPLAIN QUERY PLAN SELECT * FROM orders_of_customers WHERE customer_id = 1;
