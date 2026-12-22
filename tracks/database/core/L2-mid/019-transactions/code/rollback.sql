BEGIN;
UPDATE accounts SET balance = balance - 200 WHERE id = 1;
SELECT owner, balance FROM accounts;
ROLLBACK;

SELECT owner, balance FROM accounts;
