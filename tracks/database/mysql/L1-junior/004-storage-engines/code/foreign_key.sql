CREATE TABLE parents (id INT PRIMARY KEY) ENGINE = MyISAM;
CREATE TABLE children (
    id INT PRIMARY KEY,
    parent_id INT,
    FOREIGN KEY (parent_id) REFERENCES parents (id)
) ENGINE = MyISAM;
INSERT INTO children VALUES (1, 999);
SELECT * FROM children;
