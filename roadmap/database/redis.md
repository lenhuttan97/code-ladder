# Roadmap: database/redis

- Track: `database/redis`
- Học trước: `database/core` L1 (`database/core#007–015`)
- Nguồn chính:
  - https://redis.io/docs/latest/
  - https://redis.io/docs/latest/develop/data-types/
  - https://redis.io/docs/latest/operate/oss_and_stack/management/

Mục tiêu: dùng Redis đúng chỗ (cache, bộ đếm, hàng đợi nhẹ, pub/sub) và biết
giới hạn của nó. Khái niệm hàng đợi (ack, retry, consumer group) đã có ở
`queue/core`; track này chỉ dạy điều riêng của Redis.

Cài đặt: phần cài Redis ngắn nên gộp trong bài `#001`, kèm một video ngắn riêng.

## L1 — Junior
Mục tiêu bậc: dùng được Redis cho một tính năng nhỏ.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `redis-cli-strings-ttl` — `redis-cli`, string và TTL | Chạy server bằng Docker; dùng `SET`, `GET`, `INCR`, `EXPIRE` trong `redis-cli`; giải thích key hết hạn | database/core#015 | https://redis.io/docs/latest/operate/oss_and_stack/install/install-stack/docker/; https://redis.io/docs/latest/develop/data-types/strings/; https://redis.io/docs/latest/commands/expire/ |
| 002 | `hashes-and-lists` — Hash và list | Lưu đối tượng bằng hash, danh sách mới nhất bằng list | 001 | https://redis.io/docs/latest/develop/data-types/hashes/; https://redis.io/docs/latest/develop/data-types/lists/ |
| 003 | `sets-and-sorted-sets` — Set và sorted set | Lọc trùng bằng set, xếp hạng bằng sorted set | 001 | https://redis.io/docs/latest/develop/data-types/sets/; https://redis.io/docs/latest/develop/data-types/sorted-sets/ |
| 004 | `redis-from-code` — Redis từ code | Kết nối từ Python, dùng connection pool, xử lý mất kết nối | 002, 003 | https://redis.io/docs/latest/develop/clients/redis-py/ |
| 005 | `project-leaderboard` — Mini-project: bảng xếp hạng | Bảng xếp hạng trò chơi bằng sorted set, có test | 003, 004 | https://redis.io/docs/latest/develop/data-types/sorted-sets/ |

## L2 — Mid
Mục tiêu bậc: tự thêm cache và giới hạn truy cập cho một API.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 006 | `key-design` — Đặt tên và thiết kế key | Đặt tên key nhất quán, tránh key quá lớn, duyệt bằng `SCAN` thay vì `KEYS` | 004 | https://redis.io/docs/latest/develop/data-types/ |
| 007 | `rate-limiter` — Bộ đếm và rate limiter | Giới hạn số request theo cửa sổ thời gian | 001, 006 | https://redis.io/docs/latest/commands/incr/ |
| 008 | `pipelining-transactions` — Pipeline và transaction | Giảm số lượt đi về bằng pipeline; dùng `MULTI/EXEC`, `WATCH` và biết nó không rollback như SQL | 004, database/core#019 | https://redis.io/docs/latest/develop/using-commands/pipelining/; https://redis.io/docs/latest/develop/using-commands/transactions/ |
| 009 | `cache-aside` — Cache-aside | Đọc cache trước, đọc database sau, chọn TTL | 001, 006 | https://redis.io/docs/latest/commands/expire/ |
| 010 | `cache-invalidation` — Làm mới cache | Xóa cache khi dữ liệu đổi; tránh nhiều request cùng dựng lại một key | 009 | https://redis.io/docs/latest/commands/expire/ |
| 011 | `pubsub` — Pub/sub | Gửi và nhận thông báo; giải thích vì sao tin có thể mất | 004, queue/core#006 | https://redis.io/docs/latest/develop/pubsub/ |
| 012 | `streams` — Redis Streams | Đọc và ghi stream, xem tin đang chờ; chọn giữa pub/sub và stream | 011, queue/core#019 | https://redis.io/docs/latest/develop/data-types/streams/ |
| 013 | `project-cached-api` — Mini-project: API có cache và rate limit | Thêm cache và giới hạn truy cập cho một API, đo trước và sau | 007–010 | https://redis.io/docs/latest/develop/clients/redis-py/ |

## L3 — Senior
Mục tiêu bậc: thiết kế và vận hành Redis cho hệ thống thật.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 014 | `persistence` — RDB và AOF | So sánh hai cách ghi đĩa và lượng dữ liệu có thể mất | 001 | https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/ |
| 015 | `memory-eviction` — Bộ nhớ và eviction | Đặt `maxmemory`, chọn chính sách loại key | 009 | https://redis.io/docs/latest/develop/reference/eviction/ |
| 016 | `replication-sentinel` — Replication và Sentinel | Thêm bản sao, tự chuyển khi máy chính hỏng; nêu dữ liệu có thể mất | 014 | https://redis.io/docs/latest/operate/oss_and_stack/management/replication/; https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/ |
| 017 | `cluster` — Redis Cluster | Chia key theo hash slot, dùng hash tag, nêu giới hạn lệnh nhiều key | 016 | https://redis.io/docs/latest/operate/oss_and_stack/management/scaling/ |
| 018 | `lua-scripts` — Script Lua | Gộp nhiều lệnh thành một bước nguyên tử | 008 | https://redis.io/docs/latest/develop/programmability/eval-intro/ |
| 019 | `distributed-locks` — Khóa phân tán | Viết khóa có hạn và mã sở hữu; nêu khi nào khóa này không đủ an toàn | 018 | https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/ |
| 020 | `security` — Bảo mật Redis | Bật xác thực, ACL, không mở cổng ra Internet | 001 | https://redis.io/docs/latest/operate/oss_and_stack/management/security/ |
| 021 | `project-failover-drill` — Mini-project: diễn tập sự cố | Dựng bản sao và Sentinel, tắt máy chính, đo thời gian gián đoạn và dữ liệu mất | 014–016 | https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 022 | `event-loop-latency` — Event loop và độ trễ | Giải thích vì sao một lệnh chậm chặn các lệnh khác; vai trò của I/O thread | 008, 015 | https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/latency/ |
| 023 | `benchmarking` — Đo hiệu năng | Đo bằng `redis-benchmark`, đọc đúng kết quả | 022 | https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/ |
| 024 | `when-not-redis` — Khi nào không dùng Redis | So sánh Redis với Memcached, database chính và Kafka theo yêu cầu thật | 017, 022, queue/kafka#019 | https://redis.io/docs/latest/ |
| 025 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề Redis cho người mới | 022–024 | — |

Cập nhật 2026-12-22 (rà cho người mới): gộp `install-redis-cli` và `strings-and-ttl` thành `#001`.
