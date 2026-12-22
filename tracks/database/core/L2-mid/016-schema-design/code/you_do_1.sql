CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE addresses (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    street TEXT NOT NULL
);
INSERT INTO customers VALUES (1, 'Lan'), (2, 'Minh');
INSERT INTO addresses VALUES (1, 1, '12 Lê Lợi'), (2, 1, '5 Hai Bà Trưng'), (3, 2, '9 Trần Phú');

SELECT customers.name, COUNT(*) AS address_count
FROM customers
JOIN addresses ON addresses.customer_id = customers.id
GROUP BY customers.id
ORDER BY customers.id;
