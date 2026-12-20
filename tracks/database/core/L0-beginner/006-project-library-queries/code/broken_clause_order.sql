CREATE TABLE sach (
    ma INTEGER PRIMARY KEY,
    tieu_de TEXT,
    tac_gia TEXT,
    gia REAL,
    loai TEXT,
    nam_xuat_ban INTEGER
);
INSERT INTO sach VALUES (1, 'Lập trình Python', 'Nguyễn Văn A', 120000, 'Tin học', 2021);
INSERT INTO sach VALUES (2, 'Cơ sở dữ liệu', 'Trần Thị B', 95000, 'Tin học', 2020);
SELECT ma, tieu_de, gia FROM sach LIMIT 3 ORDER BY gia;
