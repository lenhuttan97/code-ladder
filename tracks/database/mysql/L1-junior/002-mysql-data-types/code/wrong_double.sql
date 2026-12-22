CREATE TABLE payments (amount DOUBLE);
INSERT INTO payments VALUES (0.1), (0.2);
SELECT SUM(amount) = 0.3 AS equal_to_expected FROM payments;
