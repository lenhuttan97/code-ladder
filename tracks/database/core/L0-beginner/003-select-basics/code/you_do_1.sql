CREATE TABLE sinh_vien (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    diem REAL
);
INSERT INTO sinh_vien VALUES (1, 'Nguyễn Văn A', 8.5);
INSERT INTO sinh_vien VALUES (2, 'Trần Thị B', 9.0);
SELECT * FROM sinh_vien;
SELECT ten, diem FROM sinh_vien;
