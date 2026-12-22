CREATE TABLE mon_hoc (
    ma INTEGER PRIMARY KEY,
    ten TEXT NOT NULL,
    so_tin_chi INTEGER
);
INSERT INTO mon_hoc VALUES (101, 'Lập trình Python', 3);
INSERT INTO mon_hoc VALUES (102, 'Cơ sở dữ liệu', 4);
SELECT * FROM mon_hoc;
