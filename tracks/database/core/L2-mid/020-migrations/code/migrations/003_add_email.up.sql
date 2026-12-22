ALTER TABLE customers ADD COLUMN email TEXT;
UPDATE customers SET email = 'unknown-' || id || '@example.com';
CREATE UNIQUE INDEX idx_customers_email ON customers (email);
