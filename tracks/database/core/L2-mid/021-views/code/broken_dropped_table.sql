CREATE VIEW contacts AS SELECT name, phone FROM customers;
DROP TABLE customers;
SELECT * FROM contacts;
