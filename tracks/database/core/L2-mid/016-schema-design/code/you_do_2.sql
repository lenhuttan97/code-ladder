CREATE TABLE movies (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
);
CREATE TABLE actors (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE movie_roles (
    movie_id INTEGER NOT NULL REFERENCES movies (id),
    actor_id INTEGER NOT NULL REFERENCES actors (id),
    role_name TEXT NOT NULL,
    PRIMARY KEY (movie_id, actor_id, role_name)
);
INSERT INTO movies VALUES (1, 'Phim A'), (2, 'Phim B');
INSERT INTO actors VALUES (1, 'An'), (2, 'Bình');
INSERT INTO movie_roles VALUES (1, 1, 'người anh'), (1, 1, 'người em'), (1, 2, 'bác sĩ'), (2, 2, 'giáo viên');

SELECT actors.name, movies.title, movie_roles.role_name
FROM movie_roles
JOIN movies ON movies.id = movie_roles.movie_id
JOIN actors ON actors.id = movie_roles.actor_id
ORDER BY movies.id, actors.id, movie_roles.role_name;
