# Roadmap: queue/kafka

- Track: `queue/kafka`
- Học trước: `queue/core` L1 (`queue/core#007–012`)
- Nguồn chính:
  - https://kafka.apache.org/documentation/
  - https://kafka.apache.org/quickstart
  - https://developer.confluent.io/courses/

Chỉ dạy điều riêng của Kafka. Khái niệm giao nhận, idempotency, outbox ở
`queue/core`.

Cài đặt: phần cài Kafka ngắn nên gộp trong bài `#001`, kèm một video ngắn riêng.

## L1 — Junior
Mục tiêu bậc: dùng được Kafka cho một luồng sự kiện nhỏ.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `first-topic` — Topic, gửi và nhận | Chạy một broker KRaft bằng Docker; tạo topic, gửi và đọc bằng CLI và code | queue/core#012 | https://kafka.apache.org/quickstart; https://kafka.apache.org/documentation/#intro_concepts_and_terms |
| 002 | `partitions-keys` — Partition và key | Key quyết định partition; thứ tự trong một partition | 001 | https://kafka.apache.org/documentation/#intro_concepts_and_terms |
| 003 | `consumer-groups` — Consumer group | Chia partition cho consumer, rebalance | 002 | https://kafka.apache.org/documentation/#consumerconfigs |
| 004 | `offsets-commit` — Offset và commit | Commit tự động và thủ công, đọc lại từ đầu | 003 | https://kafka.apache.org/documentation/#consumerconfigs_enable.auto.commit |
| 005 | `project-clickstream` — Mini-project: đếm lượt xem | Producer gửi sự kiện xem trang, consumer group đếm theo trang | 002–004 | https://kafka.apache.org/quickstart |

## L2 — Mid
Mục tiêu bậc: tự vận hành Kafka cho một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 006 | `replication-isr` — Replication và ISR | Replication factor, in-sync replica, `min.insync.replicas` | 004 | https://kafka.apache.org/documentation/#replication |
| 007 | `producer-acks-idempotence` — acks và idempotent producer | `acks=all`, idempotent producer, retry không trùng | 006, queue/core#009 | https://kafka.apache.org/documentation/#producerconfigs_enable.idempotence |
| 008 | `retention-compaction` — Retention và compaction | Giữ theo thời gian, dung lượng, log compaction | 006 | https://kafka.apache.org/documentation/#compaction |
| 009 | `schema-registry` — Schema Registry | Avro/JSON Schema và tương thích schema | 008, queue/core#024 | https://docs.confluent.io/platform/current/schema-registry/index.html |
| 010 | `kafka-connect` — Kafka Connect | Đưa dữ liệu từ DB vào Kafka không viết code | 008 | https://kafka.apache.org/documentation/#connect |
| 011 | `error-handling-dlq` — Lỗi và dead letter topic | Retry topic, dead letter topic cho consumer | 004, queue/core#011 | https://developer.confluent.io/courses/architecture/consumer-group-protocol/ |
| 012 | `share-groups` — Share group: Kafka như hàng đợi | Nhiều consumer cùng đọc một partition, ack từng tin; so với consumer group; biết cái giá là mất thứ tự trong partition (production từ Kafka 4.2) | 011, queue/core#017 | https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/; https://cwiki.apache.org/confluence/display/KAFKA/KIP-932%3A+Queues+for+Kafka |
| 013 | `project-cdc-pipeline` — Mini-project: đồng bộ DB sang search | Connect đọc thay đổi DB, consumer cập nhật chỉ mục tìm kiếm | 009–011 | https://kafka.apache.org/documentation/#connect |

## L3 — Senior
Mục tiêu bậc: thiết kế và vận hành Kafka cho hệ thống thật.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 014 | `transactions-eos` — Transaction và exactly-once | Transactional producer, read-committed consumer | 007, queue/core#023 | https://kafka.apache.org/documentation/#semantics |
| 015 | `kafka-streams` — Kafka Streams | Xử lý luồng có trạng thái: join, window, aggregate | 014 | https://kafka.apache.org/documentation/streams/ |
| 016 | `partition-sizing-ordering` — Số partition và thứ tự | Chọn số partition, giữ thứ tự theo khóa khi mở rộng | 003, queue/core#013 | https://kafka.apache.org/documentation/#intro_concepts_and_terms |
| 017 | `consumer-lag-monitoring` — Theo dõi consumer lag | Đo lag, cảnh báo, metric JMX | 016, queue/core#016 | https://kafka.apache.org/documentation/#monitoring |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 018 | `log-internals` — Bên trong log | Segment, index, page cache, zero-copy | 008 | https://kafka.apache.org/documentation/#design |
| 019 | `kafka-vs-redis-streams` — Kafka và Redis Streams | So sánh độ bền, thông lượng, vận hành | 018, queue/core#019 | https://kafka.apache.org/documentation/#design |
| 020 | `kraft-controller` — KRaft controller | Metadata quorum thay ZooKeeper | 018 | https://kafka.apache.org/documentation/#kraft |
| 021 | `capstone-teaching` — Dạy lại | Giải thích partition và offset bằng demo | 019, 020 | — |

Cập nhật 2026-12-22 (rà cho người mới): gộp `install-kraft` và `topic-produce-consume` thành `#001`; thêm `share-groups` (`#012`).
