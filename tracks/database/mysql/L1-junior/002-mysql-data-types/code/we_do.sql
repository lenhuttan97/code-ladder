CREATE TABLE orders (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    total_vnd BIGINT NOT NULL,
    discount_percent TINYINT UNSIGNED NOT NULL DEFAULT 0 CHECK (discount_percent <= 100),
    deliver_on DATE NOT NULL,
    created_at DATETIME NOT NULL DEFAULT (UTC_TIMESTAMP())
);
INSERT INTO orders (total_vnd, discount_percent, deliver_on) VALUES (3500000000, 15, '2026-03-05');
SELECT total_vnd, discount_percent, DATEDIFF(deliver_on, '2026-03-01') AS days, created_at IS NOT NULL AS has_time FROM orders;
