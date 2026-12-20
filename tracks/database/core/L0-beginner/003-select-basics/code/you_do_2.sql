CREATE TABLE don_hang (
    ma INTEGER PRIMARY KEY,
    khach_hang TEXT,
    tong_tien REAL
);
INSERT INTO don_hang VALUES (1, 'Nguyễn Văn A', 1200000.0);
INSERT INTO don_hang VALUES (2, 'Trần Thị B', 850000.0);
INSERT INTO don_hang VALUES (3, 'Nguyễn Văn A', 400000.0);
SELECT * FROM don_hang;
SELECT DISTINCT khach_hang FROM don_hang;
