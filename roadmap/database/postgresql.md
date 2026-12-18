# Roadmap: database/postgresql

- Track: `database/postgresql`
- Học trước: `database/core` L2 (`database/core#016–025`)
- Nguồn chính:
  - https://www.postgresql.org/docs/current/
  - https://www.postgresql.org/docs/current/mvcc.html
  - https://www.postgresql.org/docs/current/indexes-types.html
  - https://www.postgresql.org/docs/current/using-explain.html

Chỉ dạy điều riêng của PostgreSQL. SQL chung, khái niệm index, transaction,
isolation đã có ở `database/core`.

## L1 — Junior
Mục tiêu bậc: dùng được PostgreSQL cho một tính năng nhỏ.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `install-psql` — Cài PostgreSQL và `psql` | Chạy server bằng Docker, kết nối bằng `psql`, dùng lệnh `\d` | database/core#015 | https://www.postgresql.org/docs/current/app-psql.html |
| 002 | `pg-data-types` — Kiểu dữ liệu của PostgreSQL | Chọn `identity`, `text`, `numeric`, `timestamptz`, `uuid` | 001 | https://www.postgresql.org/docs/current/datatype.html |
| 003 | `jsonb` — JSONB | Lưu, truy vấn và index dữ liệu JSON | 002 | https://www.postgresql.org/docs/current/datatype-json.html |
| 004 | `arrays-enums` — Mảng và enum | Dùng cột mảng và kiểu enum, biết khi nào nên tách bảng | 002 | https://www.postgresql.org/docs/current/arrays.html |
| 005 | `upsert-returning` — UPSERT và RETURNING | `INSERT … ON CONFLICT` và lấy lại dòng vừa ghi | 002 | https://www.postgresql.org/docs/current/sql-insert.html |
| 006 | `project-notes-api-db` — Mini-project: lưu ghi chú có tag | Lược đồ ghi chú dùng JSONB và mảng tag, có upsert | 003–005 | https://www.postgresql.org/docs/current/datatype-json.html |

## L2 — Mid
Mục tiêu bậc: tự vận hành và tối ưu một database cho một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `roles-schemas-privileges` — Role, schema, quyền | Tạo role đọc/ghi riêng, dùng schema, cấp quyền tối thiểu | 001 | https://www.postgresql.org/docs/current/user-manag.html |
| 008 | `index-types` — Các loại index | B-tree, Hash, GIN, GiST, BRIN, index một phần và theo biểu thức | 003, database/core#018 | https://www.postgresql.org/docs/current/indexes-types.html |
| 009 | `full-text-search` — Tìm kiếm toàn văn | `tsvector`, `tsquery`, index GIN | 008 | https://www.postgresql.org/docs/current/textsearch.html |
| 010 | `explain-analyze` — EXPLAIN ANALYZE | Đọc node, chi phí ước lượng và thực tế, `BUFFERS` | 008, database/core#026 | https://www.postgresql.org/docs/current/using-explain.html |
| 011 | `advanced-constraints` — Ràng buộc nâng cao | `CHECK`, exclusion constraint, ràng buộc trì hoãn | 004 | https://www.postgresql.org/docs/current/ddl-constraints.html |
| 012 | `plpgsql-functions` — Hàm PL/pgSQL | Viết hàm và biết khi nào nên để logic trong app | 011 | https://www.postgresql.org/docs/current/plpgsql.html |
| 013 | `triggers` — Trigger | Trigger ghi lịch sử thay đổi và cái giá của trigger | 012 | https://www.postgresql.org/docs/current/triggers.html |
| 014 | `pg-dump-restore` — pg_dump và khôi phục | Sao lưu logic, khôi phục, thử khôi phục định kỳ | 007, database/core#030 | https://www.postgresql.org/docs/current/backup-dump.html |
| 015 | `project-search-service` — Mini-project: tìm kiếm sản phẩm | Tìm kiếm toàn văn có index, đo trước và sau bằng EXPLAIN | 009, 010 | https://www.postgresql.org/docs/current/textsearch.html |

## L3 — Senior
Mục tiêu bậc: thiết kế và vận hành PostgreSQL cho hệ thống thật.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 016 | `mvcc-in-postgres` — MVCC trong PostgreSQL | `xmin`/`xmax`, tuple chết, vì sao UPDATE tạo dòng mới | database/core#034 | https://www.postgresql.org/docs/current/mvcc.html |
| 017 | `vacuum-autovacuum` — VACUUM và autovacuum | Bloat, transaction ID wraparound, chỉnh autovacuum | 016 | https://www.postgresql.org/docs/current/routine-vacuuming.html |
| 018 | `locking-in-pg` — Khóa trong PostgreSQL | Khóa hàng, advisory lock, `SELECT … FOR UPDATE SKIP LOCKED` làm hàng đợi | 016, database/core#028 | https://www.postgresql.org/docs/current/explicit-locking.html |
| 019 | `serializable-ssi` — SERIALIZABLE trong PostgreSQL | Hiểu SSI và xử lý lỗi serialization bằng retry | 018, database/core#027 | https://www.postgresql.org/docs/current/transaction-iso.html |
| 020 | `declarative-partitioning` — Partition bảng | Partition theo khoảng thời gian, gỡ partition cũ | database/core#032 | https://www.postgresql.org/docs/current/ddl-partitioning.html |
| 021 | `connection-pooling` — Connection pooling | Vì sao mỗi kết nối tốn bộ nhớ; dùng PgBouncer | 007 | https://www.pgbouncer.org/usage.html |
| 022 | `streaming-replication` — Streaming replication | Dựng replica, đo độ trễ, failover thủ công | database/core#031 | https://www.postgresql.org/docs/current/warm-standby.html |
| 023 | `performance-tuning` — Chỉnh cấu hình | `shared_buffers`, `work_mem`, `effective_cache_size` và cách đo | 010 | https://www.postgresql.org/docs/current/runtime-config-resource.html |
| 024 | `pg-stat-statements` — Theo dõi truy vấn chậm | Tìm truy vấn tốn nhất bằng `pg_stat_statements` | 023 | https://www.postgresql.org/docs/current/pgstatstatements.html |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 025 | `wal-pitr` — WAL và khôi phục theo thời điểm | Giải thích WAL, checkpoint, dựng PITR | 017, 022 | https://www.postgresql.org/docs/current/continuous-archiving.html |
| 026 | `planner-internals` — Bên trong query planner | Thống kê, ước lượng số dòng, vì sao planner chọn sai và cách sửa | 024 | https://www.postgresql.org/docs/current/planner-stats.html |
| 027 | `extensions` — Extension | `pg_trgm`, PostGIS, `pgvector`: khi nào thêm extension | 008 | https://www.postgresql.org/docs/current/contrib.html |
| 028 | `logical-replication-cdc` — Logical replication và CDC | Đẩy thay đổi sang hệ khác, so với streaming replication | 022 | https://www.postgresql.org/docs/current/logical-replication.html |
| 029 | `postgres-vs-mysql` — PostgreSQL và MySQL | So sánh MVCC, index, replication, vận hành bằng số đo thật | 026, database/mysql#014 | https://www.postgresql.org/docs/current/mvcc.html |
| 030 | `capstone-teaching` — Dạy lại | Giải thích một cơ chế (MVCC, planner) cho người mới bằng demo | 025–029 | — |
