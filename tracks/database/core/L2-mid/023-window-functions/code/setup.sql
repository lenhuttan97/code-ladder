CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    sold_on TEXT NOT NULL,
    shop TEXT NOT NULL,
    seller TEXT NOT NULL,
    amount INTEGER NOT NULL
);
INSERT INTO sales VALUES
    (1, '2026-03-01', 'Huế',    'An',   300),
    (2, '2026-03-02', 'Huế',    'Bình', 500),
    (3, '2026-03-03', 'Huế',    'Chi',  500),
    (4, '2026-03-04', 'Huế',    'An',   200),
    (5, '2026-03-01', 'Đà Lạt', 'Dung', 400),
    (6, '2026-03-05', 'Đà Lạt', 'Em',   100);
