INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút bi', 0), ('VO', 'Vở', 0)
ON CONFLICT (sku) DO UPDATE SET name = EXCLUDED.name
WHERE stock.name <> EXCLUDED.name
RETURNING sku, name;

UPDATE stock SET quantity = 0 WHERE sku = 'VO';
DELETE FROM stock WHERE quantity = 0 RETURNING sku;
