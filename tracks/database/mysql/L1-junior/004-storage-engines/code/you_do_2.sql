CREATE TABLE parents (id INT PRIMARY KEY);
CREATE TABLE children (id INT PRIMARY KEY, parent_id INT, FOREIGN KEY (parent_id) REFERENCES parents (id));
INSERT IGNORE INTO children VALUES (1, 999);
SELECT COUNT(*) AS children FROM children;
