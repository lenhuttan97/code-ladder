# tt-a1i/archify

- Link: https://github.com/tt-a1i/archify
- Nhóm: ui-design · Ngôn ngữ: JavaScript · License: Apache-2.0
- Sao: 109,404 lúc 2026-12-13 · Release / commit mới nhất: v3.3.5 (2026-12-06)
- Đọc ngày: 2026-12-13

## Là gì
Archify biến bất cứ ý tưởng, câu hỏi hoặc kế hoạch nào bạn muốn hiểu, lên kế hoạch hoặc chia sẻ thành một bản minh họa tương tác (HTML). Bắt đầu với một ý tưởng, một câu hỏi hoặc một kế hoạch; mô tả nó cho agent AI, và Archify biến nó thành HTML tương tác mà bạn có thể khám phá, tùy chỉnh và chia sẻ. Từ lịch trình du lịch và bản đồ học tập đến các hệ thống phức tạp. Có 10 loại diagram, một trang câu trả lời trong 4 kiểu, chẩn đoán kiến trúc, walkthrough story với video 1080p và walkthrough PR/MR. (Nguồn: README repo)

## Vấn đề nó giải quyết
Giải thích hệ thống phức tạp bằng văn bản khó hình dung; người dùng cần một cách trực quan để khám phá, tùy chỉnh và chia sẻ kiến trúc hoặc câu trả lời cho một câu hỏi phức tạp.

## Cách hoạt động
Agent mô tả ý tưởng, Archify tạo bản minh họa HTML tương tác có thể khám phá, có thể xuất PNG/WebP/JPG dài hoặc in PDF. Có "explainer" (trang giải thích một bản: kết quả đầu tiên, rồi một panel mỗi câu hỏi, kèm bảng, bước, chart, code và diagram đã xác thực). Có thể tham khảo nguồn theo số; đoạn trích kho mã được ghim vào commit và mở trong thẻ nguồn. Có thể so sánh với Mermaid, draw.io, D2. Nguồn quan trọng: `docs/assets/`, `llms.txt`, `AGENTS.md`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Nhắn agent: "Install Archify for me by reading https://raw.githubusercontent.com/tt-a1i/archify/main/llms.txt"
- Sau đó: "Use Archify to diagram a web request: Browser calls the API, the API checks Redis, and a cache miss queries PostgreSQL and fills the cache."
- Hoặc tạo explainer: "Use Archify to answer as one page: ..."
Yêu cầu: làm việc với Cursor, Claude Code, Codex CLI và OpenCode. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là công cụ tạo HTML, không cần GPU).

## Ví dụ cụ thể
Input: "Use Archify to diagram a web request: Browser calls the API, the API checks Redis, and a cache miss queries PostgreSQL and fills the cache."
Output: Bản minh họa HTML tương tác thể hiện luồng yêu cầu web, có thể nhấn vào node để xem chi tiết, xuất ảnh/video. Ví dụ chi tiết xem README mục See Archify in action và Ask a question, get a one-page answer.

## So sánh
| Archify | Mermaid / draw.io |
|---------|-------------------|
| Bản minh họa tương tác, xuất video, cita nguồn | Diagram tĩnh, ít tương tác |
| Tạo explainer một trang với nhiều panel | Chủ yếu vẽ diagram theo cách thủ công |
| Cần agent AI để vận hành tốt | Có thể vẽ thủ công mà không cần AI |

Dùng Archify khi muốn bản minh họa tương tác từ mô tả bằng ngôn ngữ tự nhiên; dùng Mermaid/draw.io khi muốn vẽ diagram tĩnh thủ công.

## Hạn chế và rủi ro
- Cần agent AI để vận hành tốt nhất.
- License Apache-2.0, dùng được tự do.
- Dịch vụ trực tuyến và gói trả phí bên thứ ba do nhà cung cấp tương ứng vận hành, không đại diện cho Archify.

## Dùng được cho code-ladder?
Có. Track none: vẽ bản đồ kho mã và tạo diagram tương tác từ mô tả; hữu ích cho pipeline video về kiến trúc phần mềm và làm việc với agent.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: none · Độ dài ước tính: 8 phút
- Tiêu đề: "Vẽ kiến trúc phần mềm tương tác từ mô tả bằng Archify"
- Dàn ý:
  - Môi: Giải thích hệ thống phức tạp bằng văn bản khó hình dung.
  - Hứa: Archify biến ý tưởng/câu hỏi/kế hoạch thành bản minh họa HTML tương tác mà bạn có thể khám phá, tùy chỉnh và chia sẻ.
  - Giải thích với sơ đồ động: mô tả ý tưởng → agent AI → Archify tạo HTML tương tác (10 loại diagram, explainer một trang) → xuất PNG/WebP/PDF.
  - Code-demo: nhắn agent "Install Archify ... llms.txt", rồi mô tả một luồng hệ thống (ví dụ yêu cầu web qua API/Redis/PostgreSQL) (theo README, chưa chạy thử agent thực tế).
  - So sánh: Archify vs Mermaid/draw.io (tương tác + xuất video vs diagram tĩnh thủ công).
  - Lỗi hay gặp: mong Archify hoạt động tốt mà không có agent AI hướng dẫn.
  - Chốt: Archify phù hợp khi muốn hình dung kiến trúc hoặc giải thích câu hỏi phức tạp bằng bản minh họa tương tác.
- Sơ đồ động cần vẽ: Mô tả ý tưởng (ngôn ngữ tự nhiên) → agent AI → Archify → bản minh họa HTML tương tác (diagram/explainer) → xuất ảnh/video.

## Nguồn
- https://github.com/tt-a1i/archify (README)
