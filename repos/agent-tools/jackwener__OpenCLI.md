# jackwener/OpenCLI

- Link: https://github.com/jackwener/OpenCLI
- Nhóm: agent-tools · Ngôn ngữ: JavaScript · License: Apache-2.0
- Sao: 33,288 lúc 2026-12-13 · Release / commit mới nhất: v2.1.0 (2026-12-09)
- Đọc ngày: 2026-12-13

## Là gì
OpenCLI là CLI tự động hóa trình duyệt tổng thể cho agent AI và một lựa chọn thay thế cho agent-trình duyệt (Apache-2.0, 170+ adapter trang web tích hợp sẵn). Điều hướng, kiểm tra, nhấp, điền form, trích xuất và chụp ảnh trang web qua Chrome đã đăng nhập của bạn — không cần xuất cookie và không có chi phí token LLM tích hợp sẵn. Cài đặt: `npm install -g @jackwener/opencli`. OpenCLI cung cấp một bề mặt cho ba loại tự động hóa: dùng adapter tích hợp sẵn cho các trang web (Bilibili, Zhihu, Xiaohongshu, Reddit, HackerNews, Twitter/X…); để AI agent vận hành bất kỳ trang web nào qua kỹ năng `opencli-browser`; và viết adapter mới cuối cùng với `opencli browser` + kỹ năng `opencli-adapter-author`. (Nguồn: README repo)

## Vấn đề nó giải quyết
Tự động hóa web thường đòi hỏi xuất cookie, viết script Playwright/Puppeteer phức tạp, và agent AI không có bề mặt thống nhất để vận hành trình duyệt đã đăng nhập. OpenCLI biến trang web và phiên trình duyệt thành giao diện xác định cho con người và agent AI.

## Cách hoạt động
Lệnh mặc định trả JSON: `{ "ok": true, "data": ... }`; lỗi trả `{ "ok": false, "error": { "code", "message", "hint" } }` trên stdout với mã thoát khác không. Logs dùng stderr. Mọi lệnh nhóm dưới `adapter init|check|test`. Các file quan trọng: `app/`, `docs/guide/`, `docs/guide/extending-opencli.md`.

Luồng: cài OpenCLIApp hoặc `npm install -g @jackwener/opencli` → cài tiện ích mở rộng trình duyệt Chrome/Edge/Brave/Arc + daemon cục bộ → `opencli doctor` → chạy lệnh (`opencli list`, `opencli hackernews top --limit 5`).

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Tải OpenCLIApp từ opencli.info/download (khuyên dùng cho macOS/Windows)
- Hoặc `npm install -g @jackwener/opencli` (yêu cầu Node.js >= 20.18.1)
- Cài tiện ích mở rộng trình duyệt OpenCLI từ Chrome Web Store hoặc tải tập tin nén từ GitHub Releases, mở `chrome://extensions`, bật Chế độ nhà phát triển, chọn Tải giải nén
- `opencli doctor` để xác thực cài đặt
Yêu cầu: Node.js >= 20.18.1, Chrome/Edge/Brave/Arc/Chromium. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là CLI tự động hóa trình duyệt, không cần GPU).

## Ví dụ cụ thể
Input: `opencli list --site github`; `opencli browser open https://example.com --session research`; `opencli hackernews top --limit 5`. Output: JSON `{ "ok": true, "data": ... }` chứa kết quả điều hướng/trích xuất trang web. Ví dụ chi tiết xem README mục Quick Start.

## So sánh
| OpenCLI | Playwright MCP |
|---------|----------------|
| CLI cho agent, chạy qua Chrome đã đăng nhập, 170+ adapter | Thư viện điều khiển trình duyệt, người viết script |
| Không cần xuất cookie, không chi phí token LLM tích hợp | Cần viết script điều khiển |
| Dành cho agent AI vận hành web | Dành cho nhà phát triển viết bản kiểm thử tự động |

Dùng OpenCLI khi muốn agent vận hành trang web qua Chrome đã đăng nhập; dùng Playwright MCP khi cần viết bản kiểm thử tự động chi tiết.

## Hạn chế và rủi ro
- Cần tiện ích mở rộng trình duyệt và daemon cục bộ.
- License Apache-2.0, dùng được tự do.
- Truy cập trang web qua phiên đã đăng nhập có thể liên quan đến dữ liệu cá nhân; chỉ dùng trên trang bạn có quyền truy cập.

## Dùng được cho code-ladder?
Có. Track agent-tools: tự động hóa trình duyệt cho agent AI; hữu ích cho pipeline video về agent và tự động hóa web.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: none · Độ dài ước tính: 7 phút
- Tiêu đề: "Tự động hóa trang web thành CLI cho agent AI với OpenCLI"
- Dàn ý:
  - Môi: Tự động hóa web thường cần viết script Playwright phức tạp và xuất cookie, agent không có bề mặt thống nhất.
  - Hứa: OpenCLI biến trang web và phiên trình duyệt đã đăng nhập thành giao diện CLI xác định cho agent AI.
  - Giải thích với sơ đồ động: cài OpenCLI → tiện ích mở rộng trình duyệt + daemon cục bộ → lệnh `opencli <trang> <lệnh>` → điều khiển trang web qua Chrome đã đăng nhập.
  - Code-demo: `npm install -g @jackwener/opencli`, cài tiện ích mở rộng, `opencli doctor`, rồi `opencli hackernews top --limit 5` (theo README, chưa chạy thử thực tế).
  - So sánh: OpenCLI vs Playwright MCP (CLI agent + Chrome đã đăng nhập vs thư viện viết script).
  - Lỗi hay gặp: bỏ qua cài tiện ích mở rộng trình duyệt, chạy trên trang không có quyền truy cập.
  - Chốt: OpenCLI phù hợp khi muốn agent vận hành web nhanh qua Chrome đã đăng nhập.
- Sơ đồ động cần vẽ: OpenCLI → tiện ích mở rộng trình duyệt + daemon cục bộ → Chrome đã đăng nhập → kết quả JSON cho agent.

## Nguồn
- https://github.com/jackwener/OpenCLI (README)
