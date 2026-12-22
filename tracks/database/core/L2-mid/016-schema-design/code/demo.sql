INSERT INTO teachers VALUES (1, 'Hạnh'), (2, 'Dũng');
INSERT INTO courses VALUES (10, 'SQL', 1), (11, 'Python', 1), (12, 'Git', 2);
INSERT INTO students VALUES (1, 'Lan', 'lan@example.com'), (2, 'Minh', 'minh@example.com');
INSERT INTO enrollments VALUES (1, 10, '2026-09-01'), (1, 12, '2026-09-03'), (2, 10, '2026-09-02');

SELECT teachers.name AS teacher, courses.title
FROM teachers
JOIN courses ON courses.teacher_id = teachers.id
ORDER BY courses.id;

SELECT students.name AS student, courses.title, enrollments.enrolled_on
FROM enrollments
JOIN students ON students.id = enrollments.student_id
JOIN courses ON courses.id = enrollments.course_id
ORDER BY students.name, courses.title;
