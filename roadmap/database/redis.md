# Roadmap: database/redis (khung, viết chi tiết đợt sau)

- Track: `database/redis`
- Học trước: `database/core` L1
- Level dự kiến: L1–L4
- Nguồn chính: https://redis.io/docs/latest/

Mục tiêu: dùng Redis đúng chỗ (cache, bộ đếm, hàng đợi nhẹ, pub/sub) và biết
giới hạn của nó.

Chủ đề dự kiến (chưa đánh số):

- L1: cài đặt và `redis-cli`; string, hash, list, set, sorted set; TTL.
- L2: cache-aside và cache invalidation; rate limiter; pub/sub; Redis Streams
  làm hàng đợi nhẹ (từ `roadmap/queue.md#013`).
- L3: persistence (RDB, AOF); replication và Sentinel; Redis Cluster; bộ nhớ
  và eviction.
- L4: single-thread event loop và I/O threads; Redis và Memcached, Redis và
  Kafka Streams; dạy lại.
