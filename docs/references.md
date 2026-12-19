# Tài liệu tham khảo uy tín

Nguồn để kiểm chứng khi viết bài học, ngoài freeCodeCamp. Ưu tiên tài liệu
chính thức. Khi một bài học dùng nguồn nào, ghi URL đó vào `sources` của
`lesson.md`.

Đã kiểm tra ngày 2026-12-13: mọi URL trả HTTP 200, trừ các URL ghi
`(chưa xác minh)`, vốn trả 403 với `curl` (trang chặn bot, không phải link
hỏng).

## Java

| Tài liệu | Loại | Dùng khi |
|---|---|---|
| [dev.java/learn](https://dev.java/learn/) | Chính thức (Oracle) | học Java hiện đại từ đầu |
| [Java Language Specification](https://docs.oracle.com/javase/specs/) | Đặc tả chính thức | cần câu trả lời chính xác về ngôn ngữ (L3–L4) |
| [Spring Boot reference](https://docs.spring.io/spring-boot/) | Chính thức | tra cấu hình, tính năng Spring Boot |
| [Spring guides](https://spring.io/guides) | Chính thức | ví dụ Spring ngắn, chạy được |
| [Baeldung](https://www.baeldung.com/) | Cộng đồng, uy tín | ví dụ cụ thể cho Java và Spring `(chưa xác minh)` |
| [Spring Data JPA](https://spring.io/projects/spring-data-jpa) | Chính thức | truy cập database bằng repository JPA |
| [Hibernate ORM docs](https://hibernate.org/orm/documentation/) | Chính thức | mapping entity, quan hệ, tuning |
| *Effective Java*, Joshua Bloch | Sách | thói quen viết Java tốt (L2–L4) |
| [JavaGuide](https://github.com/Snailclimb/JavaGuide) | Cộng đồng (tiếng Trung) | checklist độ phủ, phân tích mã nguồn JDK (L2–L4); chỉ tham khảo, không chép |

## Python

| Tài liệu | Loại | Dùng khi |
|---|---|---|
| [Python tutorial](https://docs.python.org/3/tutorial/) | Chính thức | học ngôn ngữ từ đầu |
| [Python standard library](https://docs.python.org/3/library/) | Chính thức | tra module có sẵn |
| [PEP 8](https://peps.python.org/pep-0008/) | Chuẩn chính thức | quy ước viết code |
| [Python Packaging User Guide](https://packaging.python.org/) | Chính thức (PyPA) | đóng gói, phát hành package |
| [pytest docs](https://docs.pytest.org/) | Chính thức | viết test |
| [FastAPI](https://fastapi.tiangolo.com/) | Chính thức | xây API bằng FastAPI |
| [SQLAlchemy](https://docs.sqlalchemy.org/) | Chính thức | ORM và SQL trong Python |
| [Real Python](https://realpython.com/) | Cộng đồng, uy tín | bài giải thích chi tiết theo chủ đề `(chưa xác minh)` |
| *Fluent Python*, Luciano Ramalho | Sách | Python nâng cao (L3–L4) |

## JavaScript và Node.js

| Tài liệu | Loại | Dùng khi |
|---|---|---|
| [MDN JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript) | Tham chiếu chuẩn (Mozilla) | tra cú pháp và API của JavaScript |
| [javascript.info](https://javascript.info/) | Cộng đồng, uy tín | học JavaScript tuần tự, có bài tập |
| [ECMAScript specification](https://tc39.es/ecma262/) | Đặc tả chính thức (TC39) | hiểu cơ chế bên trong (L4) |
| [Node.js Learn](https://nodejs.org/en/learn) | Chính thức | học Node.js từ đầu |
| [Node.js API docs](https://nodejs.org/docs/latest/api/) | Chính thức | tra module có sẵn của Node.js |
| [Express](https://expressjs.com/) | Chính thức | xây API với Express |
| [Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices) | Cộng đồng, nhiều sao | kiến trúc, lỗi, bảo mật (L2–L3) |
| [You Don't Know JS Yet](https://github.com/getify/You-Dont-Know-JS) | Sách mở | hiểu sâu scope, closure, `this` (L3–L4) |

## Database

| Tài liệu | Loại | Dùng khi |
|---|---|---|
| [PostgreSQL docs](https://www.postgresql.org/docs/) | Chính thức | SQL, index, transaction, MVCC |
| [MySQL docs](https://dev.mysql.com/doc/) | Chính thức | tra tính năng MySQL/InnoDB `(chưa xác minh)` |
| [SQLite docs](https://sqlite.org/docs.html) | Chính thức | database nhúng, nhẹ |
| [Use The Index, Luke](https://use-the-index-luke.com/) | Sách mở | index và hiệu năng truy vấn (L2–L3) |

## Queue

| Tài liệu | Loại | Dùng khi |
|---|---|---|
| [RabbitMQ docs](https://www.rabbitmq.com/docs) | Chính thức | exchange, routing, ack |
| [Apache Kafka docs](https://kafka.apache.org/documentation/) | Chính thức | topic, partition, consumer group |
| [Redis docs](https://redis.io/docs/) | Chính thức | Redis Streams, cache |
| [BullMQ docs](https://docs.bullmq.io/) | Chính thức | queue job trong Node.js |
| [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) | Pattern, uy tín | gửi message an toàn cùng transaction DB (L4) |

## LLM

| Tài liệu | Loại | Dùng khi |
|---|---|---|
| [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Code của sách, Apache-2.0 | tự viết tokenizer, attention, GPT, finetune (L2–L3) |

## Lộ trình tham khảo

| Tài liệu | Dùng khi |
|---|---|
| [roadmap.sh/java](https://roadmap.sh/java) | so thứ tự chủ đề của roadmap Java |
| [roadmap.sh/python](https://roadmap.sh/python) | so thứ tự chủ đề của roadmap Python |
| [roadmap.sh/nodejs](https://roadmap.sh/nodejs) | so thứ tự chủ đề của roadmap Node.js |
| [roadmap.sh/postgresql-dba](https://roadmap.sh/postgresql-dba) | so thứ tự chủ đề của roadmap database |
