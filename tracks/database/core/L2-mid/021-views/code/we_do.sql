CREATE VIEW customer_contacts AS
SELECT id, name, '*******' || substr(phone, -3) AS masked_phone
FROM customers;

SELECT * FROM customer_contacts;
