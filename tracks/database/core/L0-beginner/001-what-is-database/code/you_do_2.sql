CREATE TABLE khach_hang (
    id INTEGER,
    ten TEXT,
    tuoi INTEGER
);
INSERT INTO khach_hang VALUES (1, 'Nguyen Van A', 25);
INSERT INTO khach_hang VALUES (2, 'Tran Thi B', 30);
INSERT INTO khach_hang VALUES (3, 'Le Van C', 22);
SELECT ten, tuoi FROM khach_hang;
