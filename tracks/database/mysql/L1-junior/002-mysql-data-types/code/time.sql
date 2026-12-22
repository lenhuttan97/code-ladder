CREATE TABLE meetings (plain DATETIME, stamped TIMESTAMP);
SET time_zone = '+07:00';
INSERT INTO meetings VALUES ('2026-03-02 09:00:00', '2026-03-02 09:00:00');
SET time_zone = '+09:00';
SELECT * FROM meetings;
