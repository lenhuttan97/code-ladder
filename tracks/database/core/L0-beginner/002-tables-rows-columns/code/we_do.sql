CREATE TABLE dishes (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    rating REAL
);
INSERT INTO dishes VALUES (1, 'Phở bò', 45000, 4.5);
INSERT INTO dishes VALUES (2, 'Bún chả', 40000, NULL);
SELECT * FROM dishes;
