CREATE TABLE people (name VARCHAR(50) NOT NULL);
INSERT INTO people VALUES ('Đức'), ('Dung'), ('Em'), ('Đan'), ('Dương');
SELECT GROUP_CONCAT(name ORDER BY name COLLATE utf8mb4_0900_ai_ci) AS default_order,
       GROUP_CONCAT(name ORDER BY name COLLATE utf8mb4_vi_0900_ai_ci) AS vietnamese_order
FROM people;
