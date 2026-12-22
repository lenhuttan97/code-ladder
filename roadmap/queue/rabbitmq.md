# Roadmap: queue/rabbitmq

- Track: `queue/rabbitmq`
- Học trước: `queue/core` L1 (`queue/core#007–012`)
- Nguồn chính:
  - https://www.rabbitmq.com/tutorials
  - https://www.rabbitmq.com/docs

Chỉ dạy điều riêng của RabbitMQ. Khái niệm ack, retry, dead letter,
idempotency ở `queue/core`.

Cài đặt: phần cài RabbitMQ ngắn nên gộp trong bài `#001`, kèm một video ngắn riêng.

## L1 — Junior
Mục tiêu bậc: dùng được RabbitMQ cho một job nền.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `first-queue` — Hàng đợi đầu tiên | Chạy RabbitMQ bằng Docker, mở Management UI; gửi và nhận tin nhắn qua AMQP 0-9-1 | queue/core#012 | https://www.rabbitmq.com/docs/download; https://www.rabbitmq.com/tutorials/tutorial-one-python |
| 002 | `exchanges` — Exchange | Direct, fanout, topic, headers | 001 | https://www.rabbitmq.com/tutorials/amqp-concepts |
| 003 | `routing-bindings` — Routing key và binding | Định tuyến tin nhắn tới đúng hàng đợi | 002 | https://www.rabbitmq.com/tutorials/tutorial-four-python |
| 004 | `ack-prefetch` — Ack và prefetch | Ack thủ công, `basic.qos` để chia việc đều | 003, queue/core#008 | https://www.rabbitmq.com/docs/confirms |
| 005 | `project-image-resize` — Mini-project: resize ảnh | Worker resize ảnh nhận việc qua topic exchange | 002–004 | https://www.rabbitmq.com/tutorials/tutorial-five-python |

## L2 — Mid
Mục tiêu bậc: tự vận hành RabbitMQ cho một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 006 | `durability` — Bền vững | Queue durable, tin nhắn persistent, khi nào vẫn mất | 004 | https://www.rabbitmq.com/docs/queues |
| 007 | `dlx-ttl` — Dead letter exchange và TTL | DLX, TTL, retry trễ bằng hàng đợi chờ | 006, queue/core#011 | https://www.rabbitmq.com/docs/dlx |
| 008 | `publisher-confirms` — Publisher confirms | Biết chắc broker đã nhận tin nhắn | 006 | https://www.rabbitmq.com/docs/confirms |
| 009 | `rpc-pattern` — Request/reply | RPC qua RabbitMQ và vì sao nên dè dặt | 003 | https://www.rabbitmq.com/tutorials/tutorial-six-python |
| 010 | `quorum-queues` — Quorum queue | Hàng đợi sao chép bằng Raft, thay classic mirrored | 006 | https://www.rabbitmq.com/docs/quorum-queues |
| 011 | `streams` — RabbitMQ Streams | Log bền trong RabbitMQ, đọc lại được | 010 | https://www.rabbitmq.com/docs/streams |
| 012 | `project-notification-service` — Mini-project: dịch vụ thông báo | Quorum queue + DLX + publisher confirms | 007, 008, 010 | https://www.rabbitmq.com/docs/quorum-queues |

## L3 — Senior
Mục tiêu bậc: thiết kế và vận hành cụm RabbitMQ.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `clustering` — Cụm RabbitMQ | Dựng cụm 3 node, xử lý mất node | 010 | https://www.rabbitmq.com/docs/clustering |
| 014 | `monitoring-prometheus` — Giám sát | Metric Prometheus, cảnh báo độ dài hàng đợi | 013, queue/core#016 | https://www.rabbitmq.com/docs/prometheus |
| 015 | `flow-control` — Flow control và giới hạn bộ nhớ | Memory/disk alarm, chặn publisher | 014 | https://www.rabbitmq.com/docs/flow-control |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 016 | `rabbitmq-vs-kafka` — RabbitMQ và Kafka | So sánh mô hình broker thông minh và log bền bằng cùng một bài toán; tính cả share group của Kafka | 015, queue/kafka#006 | https://www.rabbitmq.com/docs/streams |
| 017 | `internals` — Bên trong RabbitMQ | Erlang/OTP, các loại hàng đợi và đường đi của tin nhắn | 015 | https://www.rabbitmq.com/docs/queues |
| 018 | `capstone-teaching` — Dạy lại | Giải thích exchange/binding hoặc quorum queue bằng demo | 016, 017 | — |

Cập nhật 2026-12-22 (rà cho người mới): gộp `install-management-ui` và `hello-queue` thành `#001`.
