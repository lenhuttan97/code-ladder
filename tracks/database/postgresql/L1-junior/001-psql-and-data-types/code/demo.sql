CREATE TABLE products (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL CHECK (length(name) <= 100),
    price numeric(12, 2) NOT NULL,
    active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now()
);
\d products
INSERT INTO products (name, price) VALUES ('Trà', 0.10), ('Bánh', 0.20);
SELECT id, name, price, active FROM products;
SELECT sum(price) AS exact, sum(price::double precision) AS approximate FROM products;
