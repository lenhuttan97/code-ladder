CREATE TABLE students_bad (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    course_ids TEXT NOT NULL
);
INSERT INTO students_bad VALUES (1, 'Lan', '10,12'), (2, 'Minh', '110');

SELECT name FROM students_bad WHERE course_ids LIKE '%10%';
