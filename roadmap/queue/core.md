# Roadmap: queue/core

- Track: `queue/core`
- Học trước: `database/core` L1 (`database/core#007–015`)
- Nguồn chính:
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/
  - https://www.rabbitmq.com/tutorials
  - https://kafka.apache.org/documentation/
  - https://microservices.io/patterns/data/transactional-outbox.html

Track này dạy khái niệm chung của mọi hệ thống hàng đợi. Ví dụ chạy bằng một
hàng đợi đơn giản (list trong Redis hoặc bảng trong SQLite) để không phụ thuộc
sản phẩm; phần riêng của RabbitMQ và Kafka nằm ở `queue/rabbitmq`,
`queue/kafka`.

## L0 — Beginner
Mục tiêu bậc: giải thích được hàng đợi giải quyết vấn đề gì.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `why-queue` — Vì sao cần hàng đợi | Tách việc chậm khỏi request, giảm tải lúc cao điểm | database/core#015 | https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageChannel.html |
| 002 | `producer-consumer` — Producer và consumer | Viết producer gửi, consumer nhận trên một hàng đợi đơn giản | 001 | https://www.enterpriseintegrationpatterns.com/patterns/messaging/PointToPointChannel.html |
| 003 | `message-anatomy` — Một tin nhắn gồm gì | Payload, header, id, timestamp, correlation id | 002 | https://www.enterpriseintegrationpatterns.com/patterns/messaging/Message.html |
| 004 | `sync-vs-async` — Đồng bộ và bất đồng bộ | So sánh gọi trực tiếp và gửi qua hàng đợi bằng thời gian chờ thật | 002 | https://www.enterpriseintegrationpatterns.com/patterns/messaging/RequestReply.html |
| 005 | `queue-use-cases` — Dùng hàng đợi khi nào | Gửi email, xử lý ảnh, báo cáo; khi nào không nên dùng | 004 | https://www.rabbitmq.com/tutorials/tutorial-two-python |
| 006 | `queue-vs-pubsub-vs-log` — Queue, pub/sub, log | Phân biệt point-to-point, publish/subscribe và log bền (Kafka) | 005 | https://www.enterpriseintegrationpatterns.com/patterns/messaging/PublishSubscribeChannel.html |

## L1 — Junior
Mục tiêu bậc: xây được một job nền đáng tin với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `delivery-guarantees` — Bảo đảm giao nhận | At-most-once, at-least-once, exactly-once nghĩa là gì | 006 | https://kafka.apache.org/documentation/#semantics |
| 008 | `ack-redelivery` — Ack và giao lại | Ack sau khi xử lý xong; tin nhắn được giao lại khi consumer chết | 007 | https://www.rabbitmq.com/docs/confirms |
| 009 | `idempotency` — Idempotent consumer | Xử lý tin nhắn trùng an toàn bằng khóa idempotency | 008 | https://microservices.io/patterns/communication-style/idempotent-consumer.html |
| 010 | `retry-backoff` — Retry và backoff | Retry có giới hạn, exponential backoff, jitter | 008 | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ |
| 011 | `dead-letter` — Dead letter queue | Đưa tin nhắn lỗi vĩnh viễn ra hàng đợi riêng và xử lý lại | 010 | https://www.enterpriseintegrationpatterns.com/patterns/messaging/DeadLetterChannel.html |
| 012 | `project-email-job` — Mini-project: job gửi email | Job gửi email có retry, idempotency và dead letter | 009–011 | https://www.rabbitmq.com/tutorials/tutorial-two-python |

## L2 — Mid
Mục tiêu bậc: tự thiết kế và test được một luồng xử lý bất đồng bộ.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `ordering` — Thứ tự tin nhắn | Khi nào thứ tự quan trọng; thứ tự theo khóa thay vì toàn cục | 007 | https://kafka.apache.org/documentation/#intro_concepts_and_terms |
| 014 | `back-pressure` — Back-pressure | Consumer chậm hơn producer: giới hạn, prefetch, bỏ bớt | 012 | https://www.rabbitmq.com/docs/consumer-prefetch |
| 015 | `outbox-pattern` — Transactional outbox | Ghi DB và gửi tin nhắn không lệch nhau | 012, database/core#019 | https://microservices.io/patterns/data/transactional-outbox.html |
| 016 | `queue-monitoring` — Giám sát hàng đợi | Độ dài hàng đợi, độ trễ, tỉ lệ lỗi, cảnh báo | 012 | https://www.rabbitmq.com/docs/monitoring |
| 017 | `consumer-scaling` — Mở rộng consumer | Thêm consumer song song và giới hạn của nó | 013, 014 | https://www.enterpriseintegrationpatterns.com/patterns/messaging/CompetingConsumers.html |
| 018 | `job-queues` — Thư viện job queue | BullMQ (Node.js), Celery (Python): khi nào dùng thay broker thuần | 012 | https://docs.bullmq.io/ |
| 019 | `redis-streams` — Redis Streams làm hàng đợi nhẹ | Consumer group trên Redis Streams và giới hạn độ bền | 017 | https://redis.io/docs/latest/develop/data-types/streams/ |
| 020 | `project-order-pipeline` — Mini-project: xử lý đơn hàng | Outbox + consumer idempotent + giám sát độ trễ | 015–017 | https://microservices.io/patterns/data/transactional-outbox.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống hướng sự kiện và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 021 | `event-driven-architecture` — Kiến trúc hướng sự kiện | Event notification, event-carried state, event sourcing | 020 | https://martinfowler.com/articles/201701-event-driven.html |
| 022 | `saga` — Saga | Giao dịch nhiều service bằng choreography và orchestration | 021 | https://microservices.io/patterns/data/saga.html |
| 023 | `exactly-once-reality` — Exactly-once thật sự | Vì sao "exactly-once" cần idempotency ở đầu nhận | 009, 021 | https://kafka.apache.org/documentation/#semantics |
| 024 | `schema-evolution` — Tiến hóa schema tin nhắn | Đổi cấu trúc tin nhắn mà không làm hỏng consumer cũ | 021 | https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 025 | `choosing-a-queue` — Chọn hàng đợi | Chọn RabbitMQ, Kafka hay Redis theo yêu cầu thật; tính cả share group của Kafka (`queue/kafka#012`) | 024, queue/rabbitmq#016, queue/kafka#019 | https://www.rabbitmq.com/docs/streams; https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/ |
| 026 | `queue-internals` — Bên trong hàng đợi | Lưu trữ, sao chép, phân vùng: điểm chung của các broker | 025 | https://kafka.apache.org/documentation/#design |
| 027 | `capstone-teaching` — Dạy lại | Giải thích một cơ chế (ack, outbox) cho người mới bằng demo | 025, 026 | — |

## Đối chiếu từ `roadmap/queue.md`

| Cũ | Mới |
|---|---|
| 001–005 | `queue/core#001–005` |
| 006 rabbitmq-exchange, 007 rabbitmq-routing, 008 rabbitmq-ack | `queue/rabbitmq#002`, `#003`, `#004` |
| 009 kafka-topic, 010 kafka-partition, 011 kafka-consumer-group, 012 kafka-offset | `queue/kafka#001`, `#002`, `#003`, `#004` |
| 013 redis-streams | `#019` |
| 014 bullmq | `#018` |
| 015 delivery-guarantees, 016 idempotency, 017 dead-letter | `#007`, `#009`, `#011` |
| 018 ordering, 019 back-pressure, 020 retry-policy | `#013`, `#014`, `#010` |
| 021 message-ordering-guarantee | `queue/kafka#016` |
| 022 queue-monitoring, 023 consumer-scaling | `#016`, `#017` |
| 024 rabbitmq-vs-kafka | `queue/rabbitmq#016` |
| 025 kafka-vs-redis | `queue/kafka#019` |
| 026 outbox-pattern | `#015` |
| 027 choosing-a-queue, 028 queue-internals | `#025`, `#026` |

Bài mới: `#006`, `#008`, `#012`, `#020`, `#021`, `#022`, `#023`, `#024`,
`#027`.
