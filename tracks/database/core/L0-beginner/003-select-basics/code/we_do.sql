CREATE TABLE don_hang (
    ma INTEGER PRIMARY KEY,
    khach_hang TEXT,
    so_luong INTEGER,
    don_gia INTEGER
);
INSERT INTO don_hang VALUES (1, 'Lan', 2, 35000);
INSERT INTO don_hang VALUES (2, 'Minh', 1, 25000);
INSERT INTO don_hang VALUES (3, 'Lan', 3, 30000);
SELECT DISTINCT khach_hang FROM don_hang;
SELECT ma, so_luong * don_gia AS thanh_tien FROM don_hang;
