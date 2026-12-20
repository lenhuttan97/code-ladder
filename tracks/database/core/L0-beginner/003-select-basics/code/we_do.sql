CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia REAL,
    loai TEXT
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000.5, 'Điện tử');
INSERT INTO san_pham VALUES (2, 'Chuột', 250000.0, 'Điện tử');
INSERT INTO san_pham VALUES (3, 'Bàn phím', 450000.0, 'Thiết bị');
SELECT * FROM san_pham;
SELECT ten, gia FROM san_pham;
SELECT loai FROM san_pham;
SELECT DISTINCT loai FROM san_pham;
SELECT gia + 10000 AS gia_moi FROM san_pham;
