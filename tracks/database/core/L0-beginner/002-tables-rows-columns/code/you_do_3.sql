CREATE TABLE nhan_vien (
    ma INTEGER PRIMARY KEY,
    ho_ten TEXT,
    luong REAL,
    phong TEXT
);
INSERT INTO nhan_vien VALUES (1, 'Nguyễn Văn A', 12000000.0, 'Kỹ thuật');
INSERT INTO nhan_vien VALUES (2, 'Trần Thị B', 10000000.0, 'Nhân sự');
SELECT * FROM nhan_vien;
