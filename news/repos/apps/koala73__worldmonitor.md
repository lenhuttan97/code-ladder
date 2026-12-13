# koala73/worldmonitor

- Link: https://github.com/koala73/worldmonitor
- Nhóm: apps · Ngôn ngữ: TypeScript · License: AGPL-3.0-only
- Sao: 93,907 lúc 2026-12-13 · Release / commit mới nhất: v2.11.11 (2026-12-07)
- Đọc ngày: 2026-12-13

## Là gì
World Monitor là bảng thông tin tình huống toàn bộ thế giới real-time — tổng hợp tin tức AI, giám sát địa chính trị và cơ sở hạ tầng trong một giao diện nhận thức tình huống thống nhất. Có các biến thể trang web (world, tech, finance, commodity, happy, energy), ứng dụng desktop (Tauri) và bảng điều khiển terminal. Không cần API key cho bảng terminal. (Nguồn: README repo)

## Vấn đề nó giải quyết
Thông tin tin tức và tình hình thế giới phân mảnh trên nhiều nguồn; người dùng cần một bảng thống nhất để theo dõi tin tức, tài chính, quân sự, khí hậu, dự báo và bản đồ thực thời gian.

## Cách hoạt động
Các tính năng chính: curated news feeds tổng hợp bởi AI thành brief; dual map engine (bầu trời 3D globe.gl và bản đồ phẳng WebGL deck.gl) với catalog chung bản đồ; panel inventory các biến thể chuyên biệt; cross-stream correlation giữa quân sự, kinh tế, thiên tai và sự leo thác tensión; chỉ số độ ổn định quốc gia (CII) v14 cho 31 quốc gia Tier-1; radar tài chính (sàn chứng khoán, hàng hóa, crypto); AI cục bộ chạy với Ollama không cần API key; nhiều biến thể trang web từ một codebase; ứng dụng desktop gốc (Tauri 2) cho macOS/Windows/Linux; giao diện đa ngôn ngữ. Công nghệ chính: Vanilla TypeScript, Vite, globe.gl, Three.js, deck.gl, MapLibre GL, Tauri 2 (Rust), Ollama/OpenRouter, Transformers.js, Protocol Buffers, Redis (Upstash), Vercel Edge Functions. Nguồn quan trọng: `cli/`, `sdk/`, docs.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Tự host toàn bộ stack với Docker: `curl -fsSL https://www.worldmonitor.app/install.sh | bash`
- Hoặc phát triển local: `git clone https://github.com/koala73/worldmonitor.git && cd worldmonitor && npm install && npm run dev`
- Terminal dashboard: `npx worldmonitor` hoặc `npm install -g worldmonitor`
Yêu cầu: Node.js 24 (pin trong `.nvmrc`) cho phát triển local. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có.

## Ví dụ cụ thể
Mở http://localhost:3000 sau khi cài (hoặc tùy port qua `DEV_PORT` trong `.env.local`). Chạy `npx worldmonitor tools` để liệt kê mọi công cụ MCP (không cần API key). Ví dụ chi tiết xem README mục Quick Start và Programmatic Access.

## So sánh
| World Monitor | Bảng tin tức cá nhân |
|---------------|----------------------|
| Nhiều biến thể (world/tech/finance/…) từ một codebase | Thường chỉ một chủ đề |
| Có bản đồ 3D, chỉ số độ ổn định quốc gia, AI cục bộ | Chủ yếu là danh sách tin tức |
| Có terminal dashboard và ứng dụng desktop | Thường chỉ trang web |

Dùng World Monitor khi muốn bảng thông tin tình huống toàn diện, đa biến thể; dùng bảng tin tức cá nhân khi chỉ quan tâm một chủ đề hẹp.

## Hạn chế và rủi ro
- Một số tính năng nguồn dữ liệu cần credential (xem `.env.example`).
- License AGPL-3.0-only (copyleft), cần tuân thủ nếu dùng làm dịch vụ/SaaS.
- Bản desktop cần Tauri và build riêng theo hệ điều hành.

## Dùng được cho code-ladder?
Có. Track apps: xây dựng ứng dụng dashboard theo dõi dữ liệu real-time; hữu ích cho pipeline video về ứng dụng web/desktop.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: apps · Độ dài ước tính: 7 phút
- Tiêu đề: "Bảng điều khiển thông tin thế giới real-time tự host với World Monitor"
- Dàn ý:
  - Môi: Thông tin thế giới phân mảnh trên nhiều nguồn, thiếu bảng thống nhất.
  - Hứa: World Monitor tổng hợp tin tức, địa chính trị, tài chính, bản đồ 3D vào một bảng điều khiển real-time.
  - Giải thích với sơ đồ động: các nguồn tin tức → AI tổng hợp → bản đồ 3D (globe.gl/deck.gl) và panel biến thể → hiển thị trên web/desktop/terminal.
  - Code-demo: `curl -fsSL https://www.worldmonitor.app/install.sh | bash`, rồi mở http://localhost:3000 (theo README, chưa chạy thử thực tế).
  - So sánh: World Monitor vs bảng tin tức cá nhân (đa biến thể + bản đồ vs danh sách tin nhẹ).
  - Lỗi hay gặp: bỏ qua yêu cầu credential cho một số nguồn dữ liệu, cài sai Node.js phiên bản.
  - Chốt: World Monitor phù hợp khi muốn theo dõi tình hình thế giới từ nhiều khía cạnh trong một ứng dụng.
- Sơ đồ động cần vẽ: Nguồn dữ liệu (tin tức, tài chính, quân sự, khí hậu) → xử lý/AI tổng hợp → hiển thị qua bản đồ 3D và các panel biến thể.

## Nguồn
- https://github.com/koala73/worldmonitor (README)
