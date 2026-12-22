CREATE TABLE parents (id INT PRIMARY KEY);
CREATE TABLE children (id INT PRIMARY KEY, parent_id INT);
INSERT INTO children VALUES (1, 999);
ALTER TABLE children ADD FOREIGN KEY (parent_id) REFERENCES parents (id);
