CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    credits INTEGER
);
INSERT INTO courses VALUES (101, 'Lập trình Python', 3);
INSERT INTO courses VALUES (102, 'Cơ sở dữ liệu', 4);
SELECT * FROM courses;
