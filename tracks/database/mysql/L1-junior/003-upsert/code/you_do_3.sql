CREATE TABLE movements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    stock_id INT NOT NULL,
    FOREIGN KEY (stock_id) REFERENCES stock (id) ON DELETE CASCADE
);
INSERT INTO movements (stock_id) VALUES (1);
REPLACE INTO stock (sku, quantity) VALUES ('BUT', 30);
SELECT COUNT(*) AS movements_left FROM movements;
