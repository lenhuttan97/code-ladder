PRAGMA foreign_keys = ON;

CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE lists (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    UNIQUE (user_id, name)
);

CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    list_id INTEGER NOT NULL REFERENCES lists (id) ON DELETE CASCADE,
    title TEXT NOT NULL CHECK (title <> ''),
    due_on TEXT,
    done_at TEXT
);

INSERT INTO users (id, email) VALUES (1, 'lan@example.com'), (2, 'minh@example.com');
INSERT INTO lists (id, user_id, name) VALUES (1, 1, 'Nhà'), (2, 1, 'Công ty'), (3, 1, 'Du lịch'), (4, 2, 'Nhà');
INSERT INTO tasks (list_id, title, due_on, done_at) VALUES
    (1, 'Mua sữa', '2026-03-02', NULL),
    (1, 'Trả tiền điện', '2026-03-01', '2026-03-01'),
    (2, 'Gửi báo cáo', '2026-03-04', NULL),
    (2, 'Đặt phòng họp', NULL, NULL),
    (4, 'Sửa bóng đèn', '2026-03-02', NULL);
