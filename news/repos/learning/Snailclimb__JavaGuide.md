# Snailclimb/JavaGuide

- Link: https://github.com/Snailclimb/JavaGuide
- Nhóm: learning · Ngôn ngữ: Markdown (site VuePress, GitHub ghi JavaScript) · License: Apache-2.0 (GitHub); README thêm điều kiện ghi nguồn khi đăng lại
- Sao: 159,880 lúc 2026-12-14 · Release / commit mới nhất: không có release; push 2026-12-11
- Đọc ngày: 2026-12-14

## Là gì
JavaGuide là bộ tài liệu tiếng Trung "Java 面试 & 后端通用面试指南": tổng hợp kiến thức Java và backend theo dạng "điểm kiến thức + câu hỏi phỏng vấn". Đọc online tại https://javaguide.cn, có bản tiếng Anh (`README_EN.md`) và tiếng Nhật. Tác giả có thêm repo AIGuide về LLM, Agent, RAG, MCP. (Nguồn: README repo)

## Vấn đề nó giải quyết
Người học Java backend thường học rời rạc, không biết thiếu gì trước phỏng vấn. JavaGuide gom một danh mục đủ rộng (Java, máy tính cơ bản, database, công cụ, system design, phân tán, hiệu năng cao) với các bài phân tích mã nguồn sâu.

## Cách hoạt động
Nội dung là file Markdown trong `docs/`, chia theo chủ đề (từ mục lục README):
- Java: cơ bản, collection (phân tích mã nguồn `ArrayList`, `HashMap`, `ConcurrentHashMap`, …), IO/NIO, concurrency, JVM, tính năng mới.
- Máy tính cơ bản: hệ điều hành, mạng, cấu trúc dữ liệu, thuật toán.
- Database: MySQL, Redis, MongoDB; search engine.
- Công cụ: Maven, Gradle, Docker, Git.
- System design: Spring/Spring Boot, MyBatis, xác thực, job hẹn giờ, push realtime.
- Phân tán: lý thuyết và giao thức, RPC, ZooKeeper, API gateway; hiệu năng cao; high availability.

## Cài đặt và dùng thử
Không cần cài: đọc tại https://javaguide.cn hoặc file Markdown trên GitHub.

## Ví dụ cụ thể
`docs/java/collection/hashmap-source-code.md`: phân tích `HashMap` qua mã nguồn: bảng băm, xử lý va chạm bằng danh sách liên kết rồi cây đỏ đen, quá trình resize. Hợp với bài `java` L3 "HashMap hoạt động bên trong thế nào".

## So sánh
| JavaGuide | Baeldung | dev.java/learn |
|---|---|---|
| Tiếng Trung (có bản EN), hướng phỏng vấn | Tiếng Anh, hướng ví dụ thực hành | Chính thức của Oracle |
| Rộng: Java + DB + phân tán | Sâu theo từng chủ đề Java/Spring | Ngôn ngữ Java hiện đại |
| Mã nguồn JDK và cơ chế bên trong | Ví dụ code chạy được | Chuẩn, ít về backend |

Dùng JavaGuide làm **checklist độ phủ** cho `roadmap/java/*.md`, `roadmap/database/*.md`, `roadmap/queue/*.md` ở L2–L4. Kiểm chứng lại bằng tài liệu chính thức trong `docs/references.md` trước khi đưa vào `lesson.md`.

## Hạn chế và rủi ro
- Chủ yếu tiếng Trung; bản EN có thể không đầy đủ (chưa xác minh).
- README yêu cầu ghi nguồn khi đăng lại và cảnh báo xử lý pháp lý nếu sao chép: chỉ dùng làm tham khảo, viết lại bằng lời mình, ghi URL trong `sources`.
- Hướng phỏng vấn: có xu hướng liệt kê, thiếu ví dụ chạy được.
- Một số mục dẫn sang chuyên mục trả phí (《Java 面试指北》).

## Dùng được cho code-ladder?
Có, làm nguồn bài giảng tham khảo và checklist cho track `java` (L2–L4), `database` (MySQL, Redis) và phần phân tán của `queue`. Phần "phân tích mã nguồn" hợp với video `tech` L3–L4.

## Ý tưởng video
- Loại: tech · Level: L3 · Track: java · Độ dài ước tính: 10 phút
- Tiêu đề: "HashMap bên trong: từ mảng, danh sách tới cây đỏ đen"
- Dàn ý:
  - Mồi: `get()` gần như O(1), vậy khi nào nó chậm?
  - Hứa: mở mã nguồn JDK xem `put` chạy thế nào.
  - Giải thích với sơ đồ động: hash → index bucket → va chạm → treeify khi ≥ 8 → resize.
  - Code/demo: chèn key có hash trùng, đo thời gian.
  - So sánh: Java `HashMap` vs Python `dict` vs JS `Map`.
  - Lỗi hay gặp: key mutable, `hashCode` không khớp `equals`.
  - Chốt: hiểu cơ chế để chọn đúng cấu trúc.
- Sơ đồ động cần vẽ: mảng bucket, danh sách liên kết biến thành cây, resize chia đôi bucket.

## Nguồn
- https://github.com/Snailclimb/JavaGuide (README)
- https://javaguide.cn
