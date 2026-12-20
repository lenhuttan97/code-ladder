CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia REAL
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000.5);
INSERT INTO san_pham VALUES (2, 'Chuột', 250000.0);
SELECT ma, ten, gia * 2 AS gia_nhan FROM san_pham;
