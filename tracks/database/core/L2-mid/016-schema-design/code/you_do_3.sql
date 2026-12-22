CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE
);
CREATE TABLE user_profiles (
    user_id INTEGER PRIMARY KEY REFERENCES users (id),
    bio TEXT NOT NULL
);
INSERT INTO users VALUES (1, 'lan@example.com'), (2, 'minh@example.com');
INSERT INTO user_profiles VALUES (1, 'Thích đọc sách');

SELECT users.email, user_profiles.bio
FROM users
LEFT JOIN user_profiles ON user_profiles.user_id = users.id
ORDER BY users.id;
