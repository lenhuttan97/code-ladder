CREATE TABLE sales (order_id INTEGER, product_name TEXT, category TEXT, shelf TEXT);
INSERT INTO sales VALUES (2, 'Bút bi', 'Văn phòng phẩm', 'Kệ A'), (3, 'Bóng', 'Thể thao', 'Kệ B');

DELETE FROM sales WHERE order_id = 3;

SELECT COUNT(*) AS sports_rows FROM sales WHERE category = 'Thể thao';
