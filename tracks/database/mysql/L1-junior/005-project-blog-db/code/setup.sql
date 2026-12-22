CREATE TABLE posts (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    slug VARCHAR(100) COLLATE utf8mb4_0900_as_cs NOT NULL UNIQUE,
    title VARCHAR(200) COLLATE utf8mb4_vi_0900_ai_ci NOT NULL,
    body TEXT NOT NULL,
    created_at DATETIME NOT NULL
);
CREATE TABLE comments (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    post_id BIGINT NOT NULL,
    author VARCHAR(50) NOT NULL,
    body VARCHAR(1000) NOT NULL,
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE
);
CREATE TABLE tags (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(30) COLLATE utf8mb4_0900_as_ci NOT NULL UNIQUE
);
CREATE TABLE post_tags (
    post_id BIGINT NOT NULL,
    tag_id INT NOT NULL,
    PRIMARY KEY (post_id, tag_id),
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES tags (id) ON DELETE CASCADE
);
CREATE TABLE daily_views (
    post_id BIGINT NOT NULL,
    day DATE NOT NULL,
    views INT UNSIGNED NOT NULL,
    PRIMARY KEY (post_id, day),
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE
);

INSERT INTO posts (slug, title, body, created_at) VALUES
    ('hoc-mysql', 'Học MySQL từ đầu', '...', '2026-03-01 02:00:00'),
    ('du-lich-hue', 'Du lịch Huế 😀', '...', '2026-03-02 02:00:00');
INSERT INTO comments (post_id, author, body) VALUES (1, 'Lan', 'Hay quá'), (1, 'Minh', 'Cảm ơn'), (2, 'Hoa', 'Đẹp');
