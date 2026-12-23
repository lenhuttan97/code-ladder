CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    grade REAL
);
INSERT INTO students VALUES (1, 'Nguyễn Văn A', 8.5);
INSERT INTO students VALUES (2, 'Trần Thị B', NULL);
SELECT * FROM students;
