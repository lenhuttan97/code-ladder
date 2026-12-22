CREATE TABLE safe_accounts (name VARCHAR(10) PRIMARY KEY, balance INT) ENGINE = InnoDB;
CREATE TABLE old_accounts (name VARCHAR(10) PRIMARY KEY, balance INT) ENGINE = MyISAM;
INSERT INTO safe_accounts VALUES ('Lan', 100), ('Minh', 0);
INSERT INTO old_accounts VALUES ('Lan', 100), ('Minh', 0);

START TRANSACTION;
UPDATE safe_accounts SET balance = balance - 50 WHERE name = 'Lan';
UPDATE old_accounts SET balance = balance - 50 WHERE name = 'Lan';
ROLLBACK;

SELECT 'InnoDB' AS engine, SUM(balance) AS total FROM safe_accounts
UNION ALL
SELECT 'MyISAM', SUM(balance) FROM old_accounts;
