CREATE TABLE sach (
    ma INTEGER PRIMARY KEY,
    tieu_de TEXT,
    tac_gia TEXT,
    gia INTEGER,
    loai TEXT,
    nam_xuat_ban INTEGER
);
INSERT INTO sach VALUES (1, 'Lập trình Python', 'Nguyễn Văn A', 120000, 'Tin học', 2021);
INSERT INTO sach VALUES (2, 'Cơ sở dữ liệu', 'Trần Thị B', 95000, 'Tin học', 2020);
INSERT INTO sach VALUES (3, 'Tôi thấy hoa vàng trên cỏ xanh', 'Nguyễn Nhật Ánh', 85000, 'Văn học', 2010);
INSERT INTO sach VALUES (4, 'Dế Mèn phiêu lưu ký', 'Tô Hoài', 60000, 'Văn học', NULL);
INSERT INTO sach VALUES (5, 'Hóa học cơ bản', 'Lê Văn C', 110000, 'Khoa học', 2019);
INSERT INTO sach VALUES (6, 'Văn học thế giới', 'Nguyễn Văn A', 70000, 'Văn học', 2015);
INSERT INTO sach VALUES (7, 'Python nâng cao', 'Nguyễn Văn A', 150000, 'Tin học', 2022);
INSERT INTO sach VALUES (8, NULL, 'Lê Văn C', 50000, 'Khoa học', 2018);
SELECT ma, tieu_de, gia FROM sach ORDER BY gia;
SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC LIMIT 3;
SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC LIMIT 3 OFFSET 3;
SELECT ma, loai, gia FROM sach ORDER BY loai, gia DESC;
