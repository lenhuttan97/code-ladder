CREATE TABLE meetings (plain timestamp, zoned timestamptz);
SET TIME ZONE 'Asia/Ho_Chi_Minh';
INSERT INTO meetings VALUES ('2026-03-02 09:00', '2026-03-02 09:00');
SELECT * FROM meetings;
SET TIME ZONE 'Asia/Tokyo';
SELECT * FROM meetings;
