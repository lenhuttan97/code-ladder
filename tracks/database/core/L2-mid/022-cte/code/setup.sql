CREATE TABLE sales (id INTEGER PRIMARY KEY, seller TEXT NOT NULL, amount INTEGER NOT NULL);
INSERT INTO sales (seller, amount) VALUES
    ('An', 300), ('An', 500), ('Bình', 200), ('Bình', 100), ('Chi', 900);

CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    parent_id INTEGER REFERENCES categories (id)
);
INSERT INTO categories VALUES
    (1, 'Điện tử', NULL), (2, 'Máy tính', 1), (3, 'Laptop', 2),
    (4, 'Điện thoại', 1), (5, 'Sách', NULL);
