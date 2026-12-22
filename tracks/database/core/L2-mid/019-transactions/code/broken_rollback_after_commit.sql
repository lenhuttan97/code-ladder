BEGIN;
DELETE FROM accounts WHERE id = 2;
COMMIT;
ROLLBACK;
SELECT owner, balance FROM accounts;
