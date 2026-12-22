CREATE TABLE stock (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sku VARCHAR(20) NOT NULL UNIQUE,
    quantity INT NOT NULL DEFAULT 0,
    note VARCHAR(50)
);
INSERT INTO stock (sku, quantity, note) VALUES ('BUT', 10, 'kệ A1'), ('VO', 5, 'kệ B2');
