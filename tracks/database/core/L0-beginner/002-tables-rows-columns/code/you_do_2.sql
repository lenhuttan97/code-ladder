CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT NOT NULL,
    gia INTEGER NOT NULL,
    can_nang_kg REAL
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000, 1.4);
INSERT INTO san_pham VALUES (2, 'Chuột', 250000, 0.1);
SELECT * FROM san_pham;
