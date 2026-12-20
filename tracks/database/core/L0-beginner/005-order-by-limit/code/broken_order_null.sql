CREATE TABLE sach (
    ma INTEGER PRIMARY KEY,
    tieu_de TEXT,
    tac_gia TEXT,
    gia REAL,
    loai TEXT,
    nam_xuat_ban INTEGER
);
INSERT INTO sach VALUES (4, 'Dế Mười Phiêu Ký', 'Tô Hoài', 60000, 'Văn học', NULL);
INSERT INTO sach VALUES (1, 'Lập trình Python', 'Nguyễn Văn A', 120000, 'Tin học', 2021);
SELECT ma, tieu_de, nam_xuat_ban FROM sach ORDER BY nam_xuat_ban;
