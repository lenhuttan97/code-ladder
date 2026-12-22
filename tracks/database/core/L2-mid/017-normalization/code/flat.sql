CREATE TABLE sales (
    order_id INTEGER,
    customer_name TEXT,
    customer_phone TEXT,
    product_name TEXT,
    category TEXT,
    shelf TEXT,
    quantity INTEGER
);
INSERT INTO sales VALUES
    (1, 'Lan',  '0901', 'Bút bi', 'Văn phòng phẩm', 'Kệ A', 3),
    (1, 'Lan',  '0901', 'Vở',     'Văn phòng phẩm', 'Kệ A', 5),
    (2, 'Minh', '0902', 'Bút bi', 'Văn phòng phẩm', 'Kệ A', 1),
    (3, 'Lan',  '0901', 'Bóng',   'Thể thao',       'Kệ B', 1);

UPDATE sales SET customer_phone = '0999' WHERE order_id = 1;

SELECT DISTINCT customer_name, customer_phone FROM sales WHERE customer_name = 'Lan';
