CREATE TABLE stock (
    sku text PRIMARY KEY,
    name text NOT NULL,
    quantity int NOT NULL CHECK (quantity >= 0),
    updated_at date NOT NULL DEFAULT '2026-01-01'
);
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 10), ('VO', 'Vở', 5);
