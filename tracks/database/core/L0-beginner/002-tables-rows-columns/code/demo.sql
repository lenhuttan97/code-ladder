CREATE TABLE sinh_vien (
    ma INTEGER PRIMARY KEY,
    ten TEXT NOT NULL,
    diem REAL
);
INSERT INTO sinh_vien VALUES (1, 'Nguyễn Văn A', 8.5);
INSERT INTO sinh_vien VALUES (2, 'Trần Thị B', NULL);
SELECT * FROM sinh_vien;
