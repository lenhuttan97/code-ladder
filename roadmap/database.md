# Roadmap: Database

- Track: `database`
- Học trước: none (tiêu chuẩn, dạy bằng SQL)
- Nguồn chính:
  - https://www.postgresql.org/docs/
  - https://dev.mysql.com/doc/
  - https://sqlite.org/docs.html

Mỗi bài ánh xạ thư mục `tracks/database/L<n>-<tier>/<nnn>-<slug>/`, số `nnn` chạy liên tục trên toàn track (L0 bắt đầu 001). Mỗi bài ghi rõ dùng cơ sở dữ liệu nào (PostgreSQL / MySQL / SQLite).

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được truy vấn đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `what-is-database` — Cơ sở dữ liệu là gì | Giải thích cơ sở dữ liệu, bảng, bản ghi; cài PostgreSQL. | — | https://www.postgresql.org/docs/ |
| 002 | `tables-rows-columns` — Bảng, hàng, cột | Tạo bảng, chỉ định kiểu dữ liệu cho cột. | 001 | https://sqlite.org/docs.html |
| 003 | `select-basics` — Truy vấn SELECT cơ bản | Lấy dữ liệu từ một bảng với SELECT. | 002 | https://www.postgresql.org/docs/ |
| 004 | `where-filtering` — Lọc với WHERE | Lọc dữ liệu theo điều kiện với WHERE. | 003 | https://dev.mysql.com/doc/ |
| 005 | `order-by-limit` — Sắp xếp và giới hạn | Sắp xếp kết quả và giới hạn số bản ghi trả về. | 004 | https://sqlite.org/docs.html |

## L1 — Junior
Mục tiêu bậc: xây dựng tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 006 | `insert` — Thêm dữ liệu (INSERT) | Thêm bản ghi mới vào bảng. | 005 | https://www.postgresql.org/docs/ |
| 007 | `update-delete` — Cập nhật và xóa | Cập nhật (UPDATE) và xóa (DELETE) bản ghi. | 006 | https://dev.mysql.com/doc/ |
| 008 | `inner-join` — Kết nối bảng INNER JOIN | Kết nối hai bảng và lấy dữ liệu ghép. | 007 | https://www.postgresql.org/docs/ |
| 009 | `left-join` — LEFT JOIN | Lấy tất cả bản bên trái cùng dữ liệu khớp bên phải. | 008 | https://sqlite.org/docs.html |
| 010 | `group-by-aggregate` — Nhóm và tổng hợp | Dùng GROUP BY với COUNT, SUM, AVG. | 009 | https://dev.mysql.com/doc/ |
| 011 | `constraints` — Ràng buộc dữ liệu | Dùng PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL. | 010 | https://www.postgresql.org/docs/ |
| 012 | `compare-three` — So sánh ba cơ sở dữ liệu | So sánh PostgreSQL, MySQL và SQLite (ưu nhược điểm, khi nào dùng). | 011 | https://www.postgresql.org/docs/, https://dev.mysql.com/doc/, https://sqlite.org/docs.html |

## L2 — Mid
Mục tiêu bậc: xây dựng và kiểm thử một tính năng một mình.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `schema-design` — Thiết kế lược đồ | Thiết kế lược đồ (schema) cho một ứng dụng. | 012 | https://www.postgresql.org/docs/ |
| 014 | `normalization` — Chuẩn hóa dữ liệu | Áp dụng các chuẩn forms (1NF, 2NF, 3NF). | 013 | https://dev.mysql.com/doc/ |
| 015 | `indexes` — Chỉ mục (index) | Tạo chỉ mục để tăng tốc truy vấn. | 014 | https://www.postgresql.org/docs/ |
| 016 | `transactions` — Giao dịch | Dùng BEGIN, COMMIT, ROLLBACK cho giao dịch. | 015 | https://dev.mysql.com/doc/ |
| 017 | `migrations` — Di chuyển lược đồ | Quản lý thay đổi lược đồ với migrations. | 016 | https://sqlite.org/docs.html |
| 018 | `views` — View | Tạo view để trùm xuống truy vấn phức tạp. | 017 | https://www.postgresql.org/docs/ |
| 019 | `backup-restore` — Sao lưu và khôi phục | Sao lưu và khôi phục cơ sở dữ liệu. | 018 | https://dev.mysql.com/doc/ |

## L3 — Senior
Mục tiêu bậc: thiết kế hệ thống và đánh giá code người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 020 | `explain-query-plan` — Lập kế hoạch truy vấn EXPLAIN | Dùng EXPLAIN để xem kế hoạch thực thi truy vấn. | 019 | https://www.postgresql.org/docs/ |
| 021 | `isolation-levels` — Mức độ phân cấp giao dịch | Hiểu READ COMMITTED, REPEATABLE READ, SERIALIZABLE. | 020 | https://dev.mysql.com/doc/ |
| 022 | `locking` — Khóa (locking) | Hiểu khóa bảng, khóa hàng và deadlock. | 021 | https://www.postgresql.org/docs/ |
| 023 | `replication` — Sao chép | Thiết lập sao chép (replication) cơ sở dữ liệu. | 022 | https://dev.mysql.com/doc/ |
| 024 | `backup-strategy` — Chiến lược sao lưu | Lập chiến lược sao lưu đầy đủ, tăng분에, phân biệt. | 023 | https://www.postgresql.org/docs/ |
| 025 | `performance-tuning` — Điều hiệu năng | Điều chỉnh hiệu năng cơ sở dữ liệu. | 024 | https://sqlite.org/docs.html |

## L4 — Master
Mục tiêu bậc: giải thích trade-off, nội bộ và giảng dạy.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 026 | `mvcc-wal` — Nội bộ: MVCC và WAL | Giải thích MVCC và Write-Ahead Log. | 025 | https://www.postgresql.org/docs/ |
| 027 | `b-tree-index` — Nội bộ: chỉ mục B-tree | Giải thích cấu trúc chỉ mục B-tree. | 026 | https://dev.mysql.com/doc/ |
| 028 | `choosing-a-db` — Chọn cơ sở dữ liệu | Hướng dẫn chọn PostgreSQL, MySQL hoặc SQLite cho trường hợp dùng. | 027 | https://www.postgresql.org/docs/, https://dev.mysql.com/doc/, https://sqlite.org/docs.html |
| 029 | `query-optimization` — Tối ưu truy vấn phức tạp | Tối ưu truy vấn nhiều bảng, vòng lặp, truy vấn con. | 028 | https://www.postgresql.org/docs/ |
| 030 | `capacity-planning` — Lập kế hoạch dung lượng | Ước lượng lưu lượng và dung lượng lưu trữ. | 029 | https://www.postgresql.org/docs/, https://dev.mysql.com/doc/, https://sqlite.org/docs.html |
