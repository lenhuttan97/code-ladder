INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 1), ('BUT', 'Bút', 2)
ON CONFLICT (sku) DO UPDATE SET quantity = EXCLUDED.quantity;
