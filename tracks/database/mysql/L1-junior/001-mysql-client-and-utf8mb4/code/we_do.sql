CREATE TABLE users (
    username VARCHAR(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci PRIMARY KEY,
    full_name VARCHAR(100) COLLATE utf8mb4_vi_0900_ai_ci NOT NULL
);
INSERT INTO users VALUES ('hoa', 'Trần Hoa'), ('hòa', 'Lê Hòa');
INSERT IGNORE INTO users VALUES ('HOA', 'Người thứ ba');
SELECT username, full_name FROM users ORDER BY full_name;
