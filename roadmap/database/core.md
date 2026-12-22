# Roadmap: database/core

- Track: `database/core`
- Học trước: none
- Thực hành trên: SQLite (không cần cài server); mỗi khái niệm có ghi chú khác
  biệt ngắn với PostgreSQL và MySQL, phần đi sâu nằm ở `database/postgresql`
  và `database/mysql`.
- Nguồn chính:
  - https://sqlite.org/lang.html
  - https://www.postgresql.org/docs/current/tutorial.html
  - https://dev.mysql.com/doc/refman/8.4/en/tutorial.html
  - https://www.freecodecamp.org/news/learn-sql-full-course/
  - https://use-the-index-luke.com/

Track này dạy phần chung của mọi cơ sở dữ liệu quan hệ. Track sản phẩm
(`database/postgresql`, `database/mysql`) không dạy lại các bài ở đây.

Cài đặt: phần cài Docker ngắn nên gộp trong bài `#015`, kèm một video ngắn riêng.

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được truy vấn đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `what-is-database` — Cơ sở dữ liệu là gì | Giải thích cơ sở dữ liệu, bảng, bản ghi; mở một file SQLite | — | https://sqlite.org/about.html |
| 002 | `tables-rows-columns` — Bảng, hàng, cột | Tạo bảng và chọn kiểu dữ liệu cho cột | 001 | https://sqlite.org/lang_createtable.html |
| 003 | `select-basics` — Truy vấn SELECT | Lấy dữ liệu từ một bảng | 002 | https://sqlite.org/lang_select.html |
| 004 | `where-filtering` — Lọc với WHERE | Lọc theo điều kiện, `AND`/`OR`, `LIKE`, `IN`, `NULL` | 003 | https://sqlite.org/lang_expr.html |
| 005 | `order-by-limit` — Sắp xếp và giới hạn | Sắp xếp và giới hạn số dòng trả về | 004 | https://sqlite.org/lang_select.html |
| 006 | `project-library-queries` — Mini-project: tra cứu thư viện sách | Trả lời 5 câu hỏi thật bằng truy vấn trên một bảng sách mẫu | 005 | https://sqlite.org/lang_select.html |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `insert` — Thêm dữ liệu | Thêm một và nhiều bản ghi | 006 | https://sqlite.org/lang_insert.html |
| 008 | `update-delete` — Cập nhật và xóa | Sửa, xóa có điều kiện và tránh xóa nhầm cả bảng | 007 | https://sqlite.org/lang_update.html |
| 009 | `inner-join` — INNER JOIN | Ghép hai bảng theo khóa | 008 | https://sqlite.org/lang_select.html |
| 010 | `outer-joins` — LEFT/RIGHT/FULL JOIN | Lấy cả bản ghi không khớp và hiểu `NULL` sinh ra | 009 | https://www.postgresql.org/docs/current/tutorial-join.html |
| 011 | `group-by-aggregate` — Nhóm và tổng hợp | `GROUP BY`, `HAVING`, `COUNT/SUM/AVG` | 010 | https://sqlite.org/lang_aggfunc.html |
| 012 | `constraints` — Ràng buộc | `PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `NOT NULL`, `CHECK` | 011 | https://sqlite.org/lang_createtable.html |
| 013 | `subqueries` — Truy vấn con | Dùng truy vấn con trong `WHERE`, `FROM`, `EXISTS` | 011 | https://sqlite.org/lang_expr.html |
| 014 | `project-todo-schema` — Mini-project: app việc cần làm | Thiết kế 3 bảng có khóa ngoại và viết truy vấn cho màn hình chính | 012, 013 | https://sqlite.org/foreignkeys.html |
| 015 | `compare-engines` — SQLite, PostgreSQL, MySQL | Cài Docker một lần, chạy PostgreSQL và MySQL trong container; biết điểm chung, khác biệt chính và khi nào dùng loại nào | 014 | https://sqlite.org/whentouse.html; https://docs.docker.com/get-started/ |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 016 | `schema-design` — Thiết kế lược đồ | Vẽ ER, chọn khóa và quan hệ 1-n, n-n | 015 | https://www.postgresql.org/docs/current/ddl.html |
| 017 | `normalization` — Chuẩn hóa | Áp dụng 1NF–3NF và biết khi nào chấp nhận phi chuẩn hóa | 016 | https://www.freecodecamp.org/news/database-normalization-1nf-2nf-3nf-table-examples/ |
| 018 | `indexes-basics` — Index là gì | Tạo index, đọc khi nào index được dùng, chi phí khi ghi | 017 | https://use-the-index-luke.com/sql/anatomy |
| 019 | `transactions` — Giao dịch và ACID | `BEGIN/COMMIT/ROLLBACK`, giải thích ACID bằng ví dụ chuyển tiền | 017 | https://sqlite.org/lang_transaction.html |
| 020 | `migrations` — Migration lược đồ | Đổi lược đồ có phiên bản, có đường lùi | 019 | https://www.postgresql.org/docs/current/ddl-alter.html |
| 021 | `views` — View | Gói truy vấn phức tạp thành view | 016 | https://sqlite.org/lang_createview.html |
| 022 | `cte` — CTE và truy vấn đệ quy | Viết `WITH` dễ đọc và `WITH RECURSIVE` cho cây | 013 | https://sqlite.org/lang_with.html |
| 023 | `window-functions` — Window function | `ROW_NUMBER`, `RANK`, tổng lũy kế với `OVER` | 011 | https://sqlite.org/windowfunctions.html |
| 024 | `sql-from-code` — SQL từ code và SQL injection | Dùng tham số ràng buộc, không nối chuỗi | 019 | https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html |
| 025 | `project-shop-orders` — Mini-project: đơn hàng cửa hàng | Lược đồ đơn hàng có transaction, index và báo cáo doanh thu | 018–024 | https://sqlite.org/lang.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 026 | `explain-basics` — Đọc kế hoạch truy vấn | Đọc `EXPLAIN QUERY PLAN`, nhận ra quét toàn bảng | 018 | https://sqlite.org/eqp.html |
| 027 | `isolation-levels` — Mức cô lập | Giải thích dirty read, non-repeatable read, phantom và 4 mức cô lập | 019 | https://www.postgresql.org/docs/current/transaction-iso.html |
| 028 | `locking-deadlock` — Khóa và deadlock | Khóa hàng, khóa bảng, tái hiện và tránh deadlock | 027 | https://www.postgresql.org/docs/current/explicit-locking.html |
| 029 | `n-plus-one` — N+1 và ORM | Nhận ra N+1 trong log, sửa bằng join hoặc batch | 024, 026 | https://use-the-index-luke.com/sql/join/nested-loops-join-n1-problem |
| 030 | `backup-concepts` — Sao lưu và khôi phục | Full, incremental, point-in-time; RPO, RTO; thử khôi phục | 020 | https://sqlite.org/backup.html |
| 031 | `replication-concepts` — Sao chép | Primary/replica, đồng bộ và bất đồng bộ, độ trễ đọc | 030 | https://www.postgresql.org/docs/current/high-availability.html |
| 032 | `partitioning-sharding` — Partition và sharding | Chia bảng lớn theo khóa và biết cái giá của sharding | 031 | https://www.postgresql.org/docs/current/ddl-partitioning.html |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 033 | `b-tree-internals` — Bên trong B-tree | Giải thích trang, phân tách nút và vì sao truy vấn khoảng nhanh | 018, 026 | https://use-the-index-luke.com/sql/anatomy/the-tree |
| 034 | `mvcc-wal-concepts` — MVCC và WAL | Giải thích nhiều phiên bản dòng và ghi log trước, không gắn sản phẩm | 027 | https://sqlite.org/wal.html |
| 035 | `sql-vs-nosql` — SQL và NoSQL | So sánh mô hình quan hệ, document, key-value bằng một bài toán | 032 | https://www.mongodb.com/resources/basics/databases/nosql-explained |
| 036 | `choosing-a-db` — Chọn cơ sở dữ liệu | Chọn SQLite, PostgreSQL, MySQL hay NoSQL theo yêu cầu thật | 035 | https://sqlite.org/whentouse.html |
| 037 | `capacity-planning` — Ước lượng dung lượng | Ước lượng dữ liệu, lưu lượng, index và chi phí | 036 | https://www.postgresql.org/docs/current/storage.html |
| 038 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề cho người mới | 033–037 | — |

## Đối chiếu từ `roadmap/database.md`

| Cũ | Mới |
|---|---|
| 001–005 | `database/core#001–005` |
| 006 insert, 007 update-delete | `#007`, `#008` |
| 008 inner-join, 009 left-join | `#009`, `#010` (mở rộng thành outer joins) |
| 010 group-by-aggregate, 011 constraints | `#011`, `#012` |
| 012 compare-three | `#015` |
| 013 schema-design, 014 normalization | `#016`, `#017` |
| 015 indexes | `#018` (khái niệm); loại index riêng ở `database/postgresql#007`, `database/mysql#006–007` |
| 016 transactions, 017 migrations, 018 views | `#019`, `#020`, `#021` |
| 019 backup-restore, 024 backup-strategy | `#030` (khái niệm); công cụ ở `database/postgresql#013`, `database/mysql#011` |
| 020 explain-query-plan | `#026`; đi sâu ở `database/postgresql#009`, `database/mysql#008` |
| 021 isolation-levels, 022 locking | `#027`, `#028` |
| 023 replication | `#031`; thực hành ở `database/postgresql#021`, `database/mysql#017` |
| 025 performance-tuning | `database/postgresql#022`, `database/mysql#020` |
| 026 mvcc-wal | `#034` (khái niệm); đi sâu ở `database/postgresql#015`, `#024`, `database/mysql#013` |
| 027 b-tree-index | `#033` |
| 028 choosing-a-db | `#036` |
| 029 query-optimization | `database/postgresql#025`, `database/mysql#019` |
| 030 capacity-planning | `#037` |

Bài mới: `#006`, `#013`, `#014`, `#022`, `#023`, `#024`, `#025`, `#029`,
`#032`, `#035`, `#038`.

Cập nhật 2026-12-22 (rà cho người mới): Docker cài một lần ở `#015`, các track sản phẩm và hàng đợi dùng lại.
