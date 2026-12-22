CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia INTEGER,
    loai TEXT
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000, 'Điện tử');
INSERT INTO san_pham VALUES (2, 'Chuột', 250000, 'Điện tử');
INSERT INTO san_pham VALUES (3, 'Ghế', 900000, 'Nội thất');
SELECT * FROM san_pham;
SELECT ten, gia FROM san_pham;
SELECT loai FROM san_pham;
SELECT DISTINCT loai FROM san_pham;
SELECT ten, gia - 50000 AS gia_giam FROM san_pham;
SELECT ten, gia FROM san_pham;
