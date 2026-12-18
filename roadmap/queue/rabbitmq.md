# Roadmap: queue/rabbitmq

- Track: `queue/rabbitmq`
- Học trước: `queue/core` L1 (`queue/core#007–012`)
- Nguồn chính:
  - https://www.rabbitmq.com/tutorials
  - https://www.rabbitmq.com/docs

Chỉ dạy điều riêng của RabbitMQ. Khái niệm ack, retry, dead letter,
idempotency ở `queue/core`.

## L1 — Junior
Mục tiêu bậc: dùng được RabbitMQ cho một job nền.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `install-management-ui` — Cài RabbitMQ | Chạy bằng Docker, mở Management UI, xem queue | queue/core#012 | https://www.rabbitmq.com/docs/download |
| 002 | `hello-queue` — Hàng đợi đầu tiên | Gửi và nhận tin nhắn qua AMQP 0-9-1 | 001 | https://www.rabbitmq.com/tutorials/tutorial-one-python |
| 003 | `exchanges` — Exchange | Direct, fanout, topic, headers | 002 | https://www.rabbitmq.com/tutorials/amqp-concepts |
| 004 | `routing-bindings` — Routing key và binding | Định tuyến tin nhắn tới đúng hàng đợi | 003 | https://www.rabbitmq.com/tutorials/tutorial-four-python |
| 005 | `ack-prefetch` — Ack và prefetch | Ack thủ công, `basic.qos` để chia việc đều | 004, queue/core#008 | https://www.rabbitmq.com/docs/confirms |
| 006 | `project-image-resize` — Mini-project: resize ảnh | Worker resize ảnh nhận việc qua topic exchange | 003–005 | https://www.rabbitmq.com/tutorials/tutorial-five-python |

## L2 — Mid
Mục tiêu bậc: tự vận hành RabbitMQ cho một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `durability` — Bền vững | Queue durable, tin nhắn persistent, khi nào vẫn mất | 005 | https://www.rabbitmq.com/docs/queues |
| 008 | `dlx-ttl` — Dead letter exchange và TTL | DLX, TTL, retry trễ bằng hàng đợi chờ | 007, queue/core#011 | https://www.rabbitmq.com/docs/dlx |
| 009 | `publisher-confirms` — Publisher confirms | Biết chắc broker đã nhận tin nhắn | 007 | https://www.rabbitmq.com/docs/confirms |
| 010 | `rpc-pattern` — Request/reply | RPC qua RabbitMQ và vì sao nên dè dặt | 004 | https://www.rabbitmq.com/tutorials/tutorial-six-python |
| 011 | `quorum-queues` — Quorum queue | Hàng đợi sao chép bằng Raft, thay classic mirrored | 007 | https://www.rabbitmq.com/docs/quorum-queues |
| 012 | `streams` — RabbitMQ Streams | Log bền trong RabbitMQ, đọc lại được | 011 | https://www.rabbitmq.com/docs/streams |
| 013 | `project-notification-service` — Mini-project: dịch vụ thông báo | Quorum queue + DLX + publisher confirms | 008, 009, 011 | https://www.rabbitmq.com/docs/quorum-queues |

## L3 — Senior
Mục tiêu bậc: thiết kế và vận hành cụm RabbitMQ.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 014 | `clustering` — Cụm RabbitMQ | Dựng cụm 3 node, xử lý mất node | 011 | https://www.rabbitmq.com/docs/clustering |
| 015 | `monitoring-prometheus` — Giám sát | Metric Prometheus, cảnh báo độ dài hàng đợi | 014, queue/core#016 | https://www.rabbitmq.com/docs/prometheus |
| 016 | `flow-control` — Flow control và giới hạn bộ nhớ | Memory/disk alarm, chặn publisher | 015 | https://www.rabbitmq.com/docs/flow-control |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 017 | `rabbitmq-vs-kafka` — RabbitMQ và Kafka | So sánh mô hình broker thông minh và log bền bằng cùng một bài toán | 016, queue/kafka#007 | https://www.rabbitmq.com/docs/streams |
| 018 | `internals` — Bên trong RabbitMQ | Erlang/OTP, các loại hàng đợi và đường đi của tin nhắn | 016 | https://www.rabbitmq.com/docs/queues |
| 019 | `capstone-teaching` — Dạy lại | Giải thích exchange/binding hoặc quorum queue bằng demo | 017, 018 | — |
