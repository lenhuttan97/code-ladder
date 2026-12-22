INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 1)
ON CONFLICT (sku) DO NOTHING
RETURNING sku;
