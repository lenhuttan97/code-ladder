# backnotprop/plannotator

- Link: https://github.com/backnotprop/plannotator
- Nhóm: agent-tools · Ngôn ngữ: TypeScript · License: Apache-2.0
- Sao: 17,318 lúc 2026-12-13 · Release / commit mới nhất: v0.29.29 (2026-12-11)
- Đọc ngày: 2026-12-13

## Là gì
Plannotator là bề mặt đánh giá cục bộ, chạy trong trình duyệt, cho agent code AI: Claude Code, Codex, Copilot CLI, Gemini CLI, OpenCode, Kiro, Droid, Amp, DeepSeek Harness, ZCode và Pi. Plannotator Inbox cũng làm việc với trợ lý cá nhân (Grok Bot, Muse, Hermes, OpenClaw). Nó cắm trực tiếp vào agent thông qua plugin, hook và lệnh. Khi agent đề xuất một quyết định, kế hoạch, html, hoặc hoàn thành công việc, ứng dụng mở trong trình duyệt và bạn đánh dấu, bình luận, rồi gửi phản hồi trực tiếp đến agent để nó thực hiện. (Nguồn: README repo)

## Vấn đề nó giải quyết
Nhiều agent làm việc độc lập mà không có lớp đánh giá giữa con người và công việc đa agent; người dùng cần một cửa sổ cục bộ duy nhất để xem thông điệp, câu hỏi, tệp và đánh giá hướng dẫn từ agent, rồi phản hồi mà không làm gián đoạn phiên agent.

## Cách hoạt động
Plannotator Inbox: một cửa sổ cục bộ duy nhất nơi agent để lại thông điệp, câu hỏi, tệp và đánh giá hướng dẫn trong khi chúng tiếp tục làm việc. Trả lời câu hỏi bằng nhấn chuột, đánh dấu tệp, rồi nhấn Send khi sẵn sàng; phản hồi của bạn quay lại phiên agent đã hỏi. Có Herdr Annotate (Plannotator trong terminal) để đánh dấu văn bản terminal và xem lại toàn bộ tài liệu Markdown và câu trả lời của agent code bên trong Herdr, rồi gửi phản hồi trực tiếp lại cho agent. Có thể chú thích-tệp HTML và trang web đang chạy trên máy của bạn qua proxy cục bộ (`plannotator annotate http://localhost:5173`). Trong đánh giá mã, nhấn **Guide** để agent sắp xếp diff thành các chương: tâm của thay đổi trước, sau đó tác động, sau đó дЫ纽. Nguồn quan trọng: `plannotator inbox`, `herdr annotate`, `plannotator annotate`, docs.

Luồng: agent đề xuất quyết định/kế hoạch → mở Plannotator trong trình duyệt → người dùng đánh dấu/bình luận → gửi phản hồi → agent thực hiện.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `plannotator inbox` (mở Inbox cục bộ)
- Claude Code, Pi, và OpenCode kết nối qua plugin của Plannotator; agent khác tiếp cận qua MCP với `plannotator inbox mcp`
- `plannotator annotate http://localhost:5173` (chú thích trang web đang chạy cục bộ)
- `herdr plugin install plannotator/herdr-annotate` (phiên terminal)
Yêu cầu: Node.js (dành cho CLI/TUI), trình duyệt. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là ứng dụng đánh giá cục bộ, không cần GPU).

## Ví dụ cụ thể
Input: `plannotator inbox` rồi xem các thông điệp/câu hỏi từ agent, bình luận và nhấn Send. Hoặc `plannotator annotate http://localhost:5173` để chú thích trang web đang chạy. Output: phản hồi của người dùng quay lại phiên agent. Ví dụ chi tiết xem README mục Plannotator Inbox và HTML artifacts.

## So sánh
| Plannotator | Đánh giá mã bằng tay |
|-------------|----------------------|
| Cửa sổ cục bộ duy nhất cho nhiều agent, phản hồi quay lại phiên agent | Người dùng mở từng công cụ riêng lẻ, không tích hợp phiên agent |
| Hoạt động với Claude Code, Codex, Copilot CLI, Gemini, OpenCode… | Thường chỉ dành cho một agent |
| Có phiên terminal (Herdr Annotate) và chú thích HTML trực tiếp | Chỉ đánh giá mã tĩnh |

Dùng Plannotator khi muốn lớp đánh giá tập trung cho nhiều agent; dùng đánh giá mã bằng tay khi chỉ cần xem diff đơn lẻ.

## Hạn chế và rủi ro
- Dữ liệu đánh giá được lưu trong thư mục dữ liệu Plannotator; cần bảo mật nếu chứa thông tin nhạy cảm.
- License Apache-2.0, dùng được tự do.
- Phụ thuộc vào agent có plugin/MCP hỗ trợ Plannotator.

## Dùng được cho code-ladder?
Có. Track agent-tools: lớp đánh giá tập trung cho agent code; hữu ích cho pipeline video về agent và quy trình đánh giá.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: none · Độ dài ước tính: 7 phút
- Tiêu đề: "Plannotator: cửa sổ đánh giá tập trung cho agent code"
- Dàn ý:
  - Môi: Nhiều agent làm việc độc lập, thiếu lớp đánh giá giữa con người và công việc đa agent.
  - Hứa: Plannotator mở cửa sổ cục bộ duy nhất nơi agent để lại thông điệp/câu hỏi/tệp, người dùng đánh dấu và gửi phản hồi quay lại phiên agent.
  - Giải thích với sơ đồ động: agent đề xuất quyết định → mở Plannotator → người dùng đánh dấu/bình luận → gửi phản hồi → agent thực hiện.
  - Code-demo: `plannotator inbox`, xem thông điệp từ agent, bình luận, nhấn Send (theo README, chưa chạy thử thực tế).
  - So sánh: Plannotator vs đánh giá mã bằng tay (cửa sổ tập trung đa agent vs xem diff đơn lẻ).
  - Lỗi hay gặp: bỏ qua cài plugin/MCP cho agent, chứa thông tin nhạy cảm trong dữ liệu đánh giá.
  - Chốt: Plannotator phù hợp khi muốn lớp đánh giá tập trung cho nhiều agent code.
- Sơ đồ động cần vẽ: Agent đề xuất → Plannotator Inbox → đánh dấu/bình luận người dùng → gửi phản hồi → agent thực hiện.

## Nguồn
- https://github.com/backnotprop/plannotator (README)
