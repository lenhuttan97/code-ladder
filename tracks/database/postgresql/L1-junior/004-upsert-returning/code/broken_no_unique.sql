INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 1)
ON CONFLICT (name) DO UPDATE SET quantity = 1;
