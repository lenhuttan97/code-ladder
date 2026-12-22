CREATE TABLE departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    floor INTEGER NOT NULL
);
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department_id INTEGER NOT NULL REFERENCES departments (id)
);
INSERT INTO departments VALUES (1, 'Kế toán', 2), (2, 'Kỹ thuật', 3);
INSERT INTO employees VALUES (1, 'An', 1), (2, 'Bình', 2), (3, 'Chi', 2);

UPDATE departments SET floor = 5 WHERE name = 'Kỹ thuật';

SELECT employees.name, departments.name AS department, departments.floor
FROM employees
JOIN departments ON departments.id = employees.department_id
ORDER BY employees.id;
