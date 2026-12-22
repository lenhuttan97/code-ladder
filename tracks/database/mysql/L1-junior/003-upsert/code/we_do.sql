CREATE TABLE attendance (
    user_id INT, day DATE, first_in TIME, last_out TIME,
    PRIMARY KEY (user_id, day)
);
INSERT INTO attendance VALUES (1, '2026-03-02', '08:05', '08:05');
INSERT INTO attendance VALUES (1, '2026-03-02', '17:30', '17:30') AS new
ON DUPLICATE KEY UPDATE
    first_in = LEAST(attendance.first_in, new.first_in),
    last_out = GREATEST(attendance.last_out, new.last_out);
SELECT * FROM attendance;
