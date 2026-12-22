CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia INTEGER,
    loai TEXT
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000, 'Điện tử');
INSERT INTO san_pham VALUES (2, 'Chuột', 250000, 'Điện tử');
INSERT INTO san_pham VALUES (3, 'Ghế', 900000, 'Nội thất');
SELECT ten, gia / 1000 AS gia_nghin_dong FROM san_pham;
