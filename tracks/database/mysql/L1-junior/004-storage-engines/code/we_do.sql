CREATE TABLE users (id INT PRIMARY KEY) ENGINE = InnoDB;
CREATE TABLE logs (id INT PRIMARY KEY) ENGINE = MyISAM;

SELECT table_name AS name, engine
FROM information_schema.tables
WHERE table_schema = DATABASE() AND engine <> 'InnoDB';

ALTER TABLE logs ENGINE = InnoDB;

SELECT table_name AS name, engine
FROM information_schema.tables
WHERE table_schema = DATABASE()
ORDER BY name;
