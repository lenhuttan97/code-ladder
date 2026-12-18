# Roadmap: database/mysql

- Track: `database/mysql`
- Học trước: `database/core` L2 (`database/core#016–025`)
- Nguồn chính:
  - https://dev.mysql.com/doc/refman/8.4/en/
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-storage-engine.html
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html

Chỉ dạy điều riêng của MySQL (InnoDB). SQL chung và khái niệm ở
`database/core`. Bản tham chiếu: MySQL 8.4 LTS.

Ghi chú nguồn (2026-12-18): `dev.mysql.com` trả HTTP 403 cho mọi truy cập
bằng công cụ (curl, kể cả header trình duyệt), nên các URL refman 8.4 dưới đây
**UNVERIFIED**: đúng cấu trúc tài liệu chính thức nhưng chưa mở được; cần mở
bằng trình duyệt trước khi viết bài.

## L1 — Junior
Mục tiêu bậc: dùng được MySQL cho một tính năng nhỏ.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `install-mysql` — Cài MySQL và client | Chạy server bằng Docker, kết nối bằng `mysql`, `SHOW TABLES` | database/core#015 | https://dev.mysql.com/doc/refman/8.4/en/mysql.html |
| 002 | `charset-collation` — utf8mb4 và collation | Chọn `utf8mb4`, hiểu collation ảnh hưởng so sánh tiếng Việt | 001 | https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8mb4.html |
| 003 | `mysql-data-types` — Kiểu dữ liệu của MySQL | `INT`, `DECIMAL`, `DATETIME` vs `TIMESTAMP`, `AUTO_INCREMENT` | 001 | https://dev.mysql.com/doc/refman/8.4/en/data-types.html |
| 004 | `upsert` — ON DUPLICATE KEY UPDATE | Ghi đè khi trùng khóa, so với `REPLACE` | 003 | https://dev.mysql.com/doc/refman/8.4/en/insert-on-duplicate.html |
| 005 | `storage-engines` — Storage engine | Vì sao InnoDB là mặc định, MyISAM thiếu gì | 001 | https://dev.mysql.com/doc/refman/8.4/en/storage-engines.html |
| 006 | `project-blog-db` — Mini-project: CSDL blog | Lược đồ bài viết, bình luận, tag với utf8mb4 và upsert | 002–005 | https://dev.mysql.com/doc/refman/8.4/en/ |

## L2 — Mid
Mục tiêu bậc: tự vận hành và tối ưu một database cho một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `clustered-index` — Clustered index của InnoDB | Bảng là cây B+ theo khóa chính; chọn khóa chính đúng | database/core#018 | https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html |
| 008 | `secondary-covering-index` — Index phụ và covering index | Index phụ trỏ về khóa chính, tránh tra lại bảng | 007 | https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html |
| 009 | `explain-mysql` — EXPLAIN của MySQL | Đọc `type`, `key`, `rows`, `EXPLAIN ANALYZE`, `FORMAT=TREE` | 008, database/core#026 | https://dev.mysql.com/doc/refman/8.4/en/explain.html |
| 010 | `json-in-mysql` — JSON trong MySQL | Cột JSON, generated column và index trên đó | 003 | https://dev.mysql.com/doc/refman/8.4/en/json.html |
| 011 | `users-privileges` — User và quyền | Tạo user, role, quyền tối thiểu | 001 | https://dev.mysql.com/doc/refman/8.4/en/access-control.html |
| 012 | `mysqldump` — Sao lưu logic | `mysqldump`, khôi phục, thử khôi phục | 011, database/core#030 | https://dev.mysql.com/doc/refman/8.4/en/mysqldump.html |
| 013 | `project-slow-page` — Mini-project: sửa trang chậm | Tìm truy vấn chậm, thêm index đúng, đo trước và sau | 009 | https://dev.mysql.com/doc/refman/8.4/en/slow-query-log.html |

## L3 — Senior
Mục tiêu bậc: thiết kế và vận hành MySQL cho hệ thống thật.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 014 | `innodb-mvcc-undo` — MVCC của InnoDB | Undo log, read view, vì sao giao dịch dài làm phình undo | database/core#034 | https://dev.mysql.com/doc/refman/8.4/en/innodb-multi-versioning.html |
| 015 | `innodb-locking` — Khóa của InnoDB | Record lock, gap lock, next-key lock; tái hiện deadlock | 014, database/core#028 | https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html |
| 016 | `repeatable-read-default` — REPEATABLE READ mặc định | Khác biệt với PostgreSQL READ COMMITTED; phantom và gap lock | 015, database/core#027 | https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html |
| 017 | `binlog` — Binary log | Định dạng ROW/STATEMENT, dùng cho replication và khôi phục | 012 | https://dev.mysql.com/doc/refman/8.4/en/binary-log.html |
| 018 | `replication` — Replication | Async, semi-sync, GTID; đo độ trễ replica | 017, database/core#031 | https://dev.mysql.com/doc/refman/8.4/en/replication.html |
| 019 | `partitioning` — Partition bảng | Partition theo khoảng, giới hạn với khóa ngoại | database/core#032 | https://dev.mysql.com/doc/refman/8.4/en/partitioning.html |
| 020 | `performance-schema` — Tìm điểm nghẽn | `performance_schema`, `sys` schema, slow log | 013 | https://dev.mysql.com/doc/refman/8.4/en/performance-schema.html |
| 021 | `buffer-pool-tuning` — Chỉnh buffer pool | `innodb_buffer_pool_size`, tỉ lệ hit, cách đo | 020 | https://dev.mysql.com/doc/refman/8.4/en/innodb-buffer-pool.html |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 022 | `redo-doublewrite` — Redo log và doublewrite | Giải thích cách InnoDB không mất dữ liệu khi sập | 014 | https://dev.mysql.com/doc/refman/8.4/en/innodb-redo-log.html |
| 023 | `innodb-cluster` — Group Replication và InnoDB Cluster | Tự động failover và cái giá của nó | 018 | https://dev.mysql.com/doc/refman/8.4/en/group-replication.html |
| 024 | `online-schema-change` — Đổi lược đồ không dừng | Online DDL của InnoDB, khi nào cần công cụ ngoài | 019 | https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl.html |
| 025 | `mysql-vs-postgres` — MySQL và PostgreSQL | So sánh bằng cùng một workload; dẫn sang `database/postgresql#029` | 022, database/postgresql#016 | https://dev.mysql.com/doc/refman/8.4/en/innodb-multi-versioning.html |
| 026 | `capstone-teaching` — Dạy lại | Giải thích một cơ chế (clustered index, gap lock) bằng demo | 022–025 | — |
