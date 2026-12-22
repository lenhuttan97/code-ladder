BEGIN;
DELETE FROM accounts;
SELECT COUNT(*) AS inside FROM accounts;
ROLLBACK;
SELECT COUNT(*) AS after_rollback FROM accounts;
