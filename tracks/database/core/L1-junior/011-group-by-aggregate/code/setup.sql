CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer TEXT NOT NULL,
    city TEXT NOT NULL,
    total INTEGER NOT NULL,
    rating INTEGER
);
INSERT INTO customers (name) VALUES ('Lan'), ('Minh'), ('Hoa'), ('Tú');
INSERT INTO orders (customer, city, total, rating) VALUES
    ('Lan', 'Huế', 50000, 5),
    ('Minh', 'Vinh', 20000, NULL),
    ('Lan', 'Huế', 70000, 4),
    ('Hoa', 'Huế', 30000, NULL),
    ('Minh', 'Vinh', 10000, 3);
