CREATE TABLE products (
    id int PRIMARY KEY,
    name text NOT NULL,
    price int NOT NULL,
    attrs jsonb NOT NULL DEFAULT '{}'
);
INSERT INTO products VALUES
    (1, 'Áo thun', 150000, '{"size": "M", "color": "đỏ"}'),
    (2, 'Sách SQL', 90000, '{"pages": 320, "tags": ["it", "sql"]}'),
    (3, 'Kệ gỗ', 700000, '{"color": "nâu", "dim": {"width": 80, "height": 120}}');
