INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút bi', 20), ('THUOC', 'Thước', 7)
ON CONFLICT (sku) DO UPDATE
SET quantity = stock.quantity + EXCLUDED.quantity,
    updated_at = '2026-03-02'
RETURNING sku, old.quantity AS before, new.quantity AS after;

SELECT sku, name, quantity, updated_at FROM stock ORDER BY sku;
