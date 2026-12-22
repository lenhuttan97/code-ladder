CREATE TABLE orders (
    id uuid PRIMARY KEY DEFAULT uuidv7(),
    total_vnd bigint NOT NULL CHECK (total_vnd > 0),
    deliver_on date NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);
INSERT INTO orders (total_vnd, deliver_on) VALUES (3500000000, '2026-03-05');
SELECT total_vnd, deliver_on - date '2026-03-01' AS days, length(id::text) AS id_length FROM orders;
