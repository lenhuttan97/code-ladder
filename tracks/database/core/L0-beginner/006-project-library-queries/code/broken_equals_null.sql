CREATE TABLE sach (
    ma INTEGER PRIMARY KEY,
    tieu_de TEXT,
    tac_gia TEXT,
    gia REAL,
    loai TEXT,
    nam_xuat_ban INTEGER
);
INSERT INTO sach VALUES (4, 'Dế Mười Phiêu Ký', 'Tô Hoài', 60000, 'Văn học', NULL);
SELECT * FROM sach WHERE nam_xuat_ban = NULL;
