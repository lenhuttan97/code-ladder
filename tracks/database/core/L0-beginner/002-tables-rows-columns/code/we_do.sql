CREATE TABLE mon_an (
    ma INTEGER PRIMARY KEY,
    ten TEXT NOT NULL,
    gia INTEGER NOT NULL,
    sao REAL
);
INSERT INTO mon_an VALUES (1, 'Phở bò', 45000, 4.5);
INSERT INTO mon_an VALUES (2, 'Bún chả', 40000, NULL);
SELECT * FROM mon_an;
