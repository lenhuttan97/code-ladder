# Roadmap: Queue (Hàng đợi)

- Track: `queue`
- Học trước: `database/006`, `database/008`, `database/010`, `database/011` (track `database` L1)
- Nguồn chính:
  - https://www.rabbitmq.com/docs
  - https://kafka.apache.org/documentation

Mỗi bài ánh xạ thư mục `tracks/queue/L<n>-<tier>/<nnn>-<slug>/`, số `nnn` chạy liên tục trên toàn track (L0 bắt đầu 001). Mỗi bài ghi rõ công cụ hàng đợi dùng (RabbitMQ / Kafka / Redis).

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình gửi/nhận tin nhắn đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `why-queue` — Tại sao cần hàng đợi | Giải thích vấn đề hàng đợi giải quyết (tách biệt xử lý, giảm tải). | database/006, database/008, database/010, database/011 | https://www.rabbitmq.com/docs |
| 002 | `producer-consumer` — Sản xuất và tiêu thụ | Viết producer gửi tin nhắn và consumer nhận tin nhắn. | 001 | https://www.rabbitmq.com/docs |
| 003 | `message-queue` — Tin nhắn trong hàng đợi | Cấu tạo một tin nhắn (payload, metadata, id). | 002 | (chưa xác minh) |
| 004 | `sync-vs-async` — Đồng bộ vs bất đồng bộ | Phân biệt xử lý đồng bộ và bất đồng bộ qua hàng đợi. | 003 | (chưa xác minh) |
| 005 | `queue-use-cases` — Trường hợp sử dụng | Liệt kê trường hợp dùng hàng đợi (email, ảnh, báo cáo). | 004 | https://www.rabbitmq.com/docs |

## L1 — Junior
Mục tiêu bậc: xây dựng tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 006 | `rabbitmq-exchange` — Trao đổi (exchange) RabbitMQ | Tạo exchange và biết kiểu direct, fanout, topic. | 005 | https://www.rabbitmq.com/docs |
| 007 | `rabbitmq-routing` — Định tuyến RabbitMQ | Dùng routing key và binding để định tuyến tin nhắn. | 006 | https://www.rabbitmq.com/docs |
| 008 | `rabbitmq-ack` — Xác nhận nhận (ack) RabbitMQ | Gửi ack sau khi xử lý xong tin nhắn. | 007 | https://www.rabbitmq.com/docs |
| 009 | `kafka-topic` — Chủ đề (topic) Kafka | Tạo topic và sản xuất tin nhắn vào Kafka. | 008 | https://kafka.apache.org/documentation |
| 010 | `kafka-partition` — Phân vùng (partition) Kafka | Hiểu phân vùng và cách tin nhắn được phân phối. | 009 | https://kafka.apache.org/documentation |
| 011 | `kafka-consumer-group` — Nhóm consumer Kafka | Hiểu nhóm consumer chia sẻ việc xử lý phân vùng. | 010 | https://kafka.apache.org/documentation |
| 012 | `kafka-offset` — Vị trí (offset) Kafka | Dùng offset để đánh dấu vị trí đã đọc. | 011 | https://kafka.apache.org/documentation |

## L2 — Mid
Mục tiêu bậc: xây dựng và kiểm thử một tính năng một mình.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `redis-streams` — Redis Streams | Dùng Redis Streams làm hàng đợi đơn giản. | 012 | (chưa xác minh) |
| 014 | `bullmq` — BullMQ | Dùng BullMQ (dựa trên Redis) để xử lý công việc nền. | 013 | (chưa xác minh) |
| 015 | `delivery-guarantees` — Bảo đảm giao hàng | Phân biệt at-most-once, at-least-once, exactly-once. | 014 | https://www.rabbitmq.com/docs |
| 016 | `idempotency` — Tính idempotent | Xử lý tin nhắn trùng lặp an toàn (idempotent). | 015 | (chưa xác minh) |
| 017 | `dead-letter` — Hàng thư không giao được | Thiết lập hàng đợi dead-letter cho tin nhắn lỗi. | 016 | https://www.rabbitmq.com/docs |
| 018 | `ordering` — Thứ tự tin nhắn | Đảm bảo và xử lý thứ tự tin nhắn trong hàng đợi. | 017 | https://www.rabbitmq.com/docs |

## L3 — Senior
Mục tiêu bậc: thiết kế hệ thống và đánh giá code người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 019 | `back-pressure` — Áp lực ngược | Xử lý áp lực ngược khi consumer chậm hơn producer. | 018 | (chưa xác minh) |
| 020 | `retry-policy` — Chính sách thử lại | Thiết lập thử lại (retry) và backoff cho tin nhắn thất bại. | 019 | (chưa xác minh) |
| 021 | `message-ordering-guarantee` — Bảo đảm thứ tự | Bảo đảm thứ tự tin nhắn trong phân vùng Kafka. | 020 | https://kafka.apache.org/documentation |
| 022 | `queue-monitoring` — Giám sát hàng đợi | Giám sát độ dài hàng đợi, tốc độ xử lý, lỗi. | 021 | https://www.rabbitmq.com/docs |
| 023 | `consumer-scaling` — Mở rộng consumer | Mở rộng số lượng consumer xử lý song song. | 022 | https://kafka.apache.org/documentation |

## L4 — Master
Mục tiêu bậc: giải thích trade-off, nội bộ và giảng dạy.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 024 | `rabbitmq-vs-kafka` — So sánh RabbitMQ vs Kafka | So sánh trade-off RabbitMQ và Kafka (theo yêu cầu). | 023 | https://www.rabbitmq.com/docs, https://kafka.apache.org/documentation |
| 025 | `kafka-vs-redis` — So sánh Kafka vs Redis Streams | So sánh Kafka và Redis Streams (độ bền, hiệu năng). | 024 | https://kafka.apache.org/documentation |
| 026 | `outbox-pattern` — Mẫu outbox | Triển khai mẫu outbox để đồng bộ DB và hàng đợi. | 025 | (chưa xác minh) |
| 027 | `choosing-a-queue` — Chọn hàng đợi phù hợp | Hướng dẫn chọn RabbitMQ, Kafka hoặc Redis cho trường hợp dùng. | 026 | https://www.rabbitmq.com/docs, https://kafka.apache.org/documentation |
| 028 | `queue-internals` — Nội bộ hàng đợi | Giải thích nội bộ hàng đợi (lưu trữ, replia, phân vùng). | 027 | (chưa xác minh) |
