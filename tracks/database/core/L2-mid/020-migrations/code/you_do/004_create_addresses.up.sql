CREATE TABLE addresses (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    street TEXT NOT NULL
);
CREATE INDEX idx_addresses_customer ON addresses (customer_id);
