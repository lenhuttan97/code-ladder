CREATE TABLE people (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL);
INSERT INTO people (name) VALUES ('Hoa'), ('Hòa'), ('Đức'), ('Dung'), ('An 😀');
DESCRIBE people;

SELECT name FROM people WHERE name = 'hoa';
SELECT name FROM people WHERE name = 'hoa' COLLATE utf8mb4_0900_as_ci;
SELECT name, CHAR_LENGTH(name) AS chars, LENGTH(name) AS bytes FROM people WHERE id IN (2, 5);
