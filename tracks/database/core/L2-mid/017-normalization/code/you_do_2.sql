CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
);
CREATE TABLE scores (
    student_id INTEGER NOT NULL REFERENCES students (id),
    course_id INTEGER NOT NULL REFERENCES courses (id),
    score REAL NOT NULL,
    PRIMARY KEY (student_id, course_id)
);
INSERT INTO students VALUES (1, 'Lan'), (2, 'Minh');
INSERT INTO courses VALUES (1, 'SQL'), (2, 'Git');
INSERT INTO scores VALUES (1, 1, 9), (1, 2, 8), (2, 1, 7.5);

SELECT students.name, courses.title, scores.score
FROM scores
JOIN students ON students.id = scores.student_id
JOIN courses ON courses.id = scores.course_id
ORDER BY students.id, courses.id;
