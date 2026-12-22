INSERT INTO stock (sku, quantity) VALUES ('BUT', 20), ('THUOC', 7) AS new
ON DUPLICATE KEY UPDATE quantity = stock.quantity + new.quantity;
SELECT * FROM stock ORDER BY id;
