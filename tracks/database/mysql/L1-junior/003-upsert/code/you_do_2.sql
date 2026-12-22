INSERT IGNORE INTO stock (sku, quantity) VALUES ('VO', 99);
SELECT quantity FROM stock WHERE sku = 'VO';
