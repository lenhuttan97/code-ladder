CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    price INTEGER,
    category TEXT,
    published_year INTEGER
);
INSERT INTO books VALUES (1, 'Lập trình Python', 'Nguyễn Văn A', 120000, 'Tin học', 2021);
INSERT INTO books VALUES (2, 'Cơ sở dữ liệu', 'Trần Thị B', 95000, 'Tin học', 2020);
INSERT INTO books VALUES (3, 'Tôi thấy hoa vàng trên cỏ xanh', 'Nguyễn Nhật Ánh', 85000, 'Văn học', 2010);
INSERT INTO books VALUES (4, 'Dế Mèn phiêu lưu ký', 'Tô Hoài', 60000, 'Văn học', NULL);
INSERT INTO books VALUES (5, 'Hóa học cơ bản', 'Lê Văn C', 110000, 'Khoa học', 2019);
INSERT INTO books VALUES (6, 'Văn học thế giới', 'Nguyễn Văn A', 70000, 'Văn học', 2015);
INSERT INTO books VALUES (7, 'Python nâng cao', 'Nguyễn Văn A', 150000, 'Tin học', 2022);
INSERT INTO books VALUES (8, NULL, 'Lê Văn C', 50000, 'Khoa học', 2018);
SELECT id, title, price FROM books WHERE price > 100000;
SELECT id, title, price FROM books WHERE category = 'Văn học' AND price < 80000;
SELECT id, title, author, category FROM books WHERE author = 'Nguyễn Văn A' OR category = 'Khoa học';
SELECT id, title, category FROM books WHERE category IN ('Tin học', 'Khoa học');
SELECT id, title FROM books WHERE title LIKE '%python%';
SELECT id, title FROM books WHERE published_year IS NULL;
