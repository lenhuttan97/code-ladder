# abhinavxd/libredesk

- Link: https://github.com/abhinavxd/libredesk
- Nhóm: apps · Ngôn ngữ: Go · License: AGPL-3.0
- Sao: 3,935 lúc 2026-12-13 · Release / commit mới nhất: v2.10.0 (2026-12-02)
- Đọc ngày: 2026-12-13

## Là gì
LibreDesk là phần mềm chăm sóc khách hàng mã opensource, tự host, dành cho email, live chat và WhatsApp. Phân phối dưới dạng một file nhị phân duy nhất. Có hộp thư chung, live chat widget, kết nối WhatsApp qua Meta Cloud API, trung tâm trợ giúp, AI assistant trả lời câu hỏi live chat, agent copilot soạn thảo trả lời và tóm tắt cuộc trò chuyện, automation, macros, auto assignment, quản lý SLA, CSAT và phân tích, quyền hạn/SSO, API và webhooks. (Nguồn: README repo)

## Vấn đề nó giải quyết
Công cụ chăm sóc khách hàng thương mại thường đắt tiền và khó tự host; nhóm doanh nghiệp muốn một giải pháp mã mở, tự host cho email/live chat/WhatsApp.

## Cách hoạt động
Backend viết bằng Go, frontend Vue.js 3 với Shadcn UI, dùng Postgres và Redis. Các thành phần chính: shared inbox (email, live chat, WhatsApp), help center (knowledge base đa ngôn ngữ), AI assistant & agent copilot, automation (tag/gán/route theo quy tắc), macros, auto assignment, SLA management, CSAT/analytics, permissions & SSO (Google/Microsoft/OIDC), activity logs, API và webhooks. Nguồn quan trọng: `backend/`, `frontend/`, `docker-compose.yml`, `config.sample.toml`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Docker: `curl -LO https://github.com/abhinavxd/libredesk/raw/main/docker-compose.yml` và `config.sample.toml`, copy sang `config.toml`, rồi `docker compose up -d`, đặt mật khẩu hệ thống qua `docker exec -it libredesk_app ./libredesk --set-system-user-password`, mở http://localhost:9000
- Hoặc tải binary mới nhất từ GitHub Releases, chỉnh `config.toml`, `./libredesk --install` rồi `./libredesk`
Yêu cầu: Docker hoặc chạy binary; Postgres, Redis. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có.

## Ví dụ cụ thể
Sau `docker compose up -d`, mở http://localhost:9000, đăng nhập với username `System` và mật khẩu đã đặt. Ví dụ chi tiết xem README mục Installation.

## So sánh
| LibreDesk | Zendesk |
|-----------|---------|
| Mã opensource, tự host, một file nhị phân | Thương mại, đắt, hosted |
| Hỗ trợ email/live chat/WhatsApp trong một hộp thư | Hỗ trợ đa kênh tương tự |
| AI assistant và agent copilot có sẵn | Có AI nhưng trả phí cao hơn |

Dùng LibreDesk khi muốn hệ thống hỗ trợ khách hàng mã opensource tự host; dùng Zendesk khi cần dịch vụ thương mại hoàn chỉnh và không muốn tự duy trì.

## Hạn chế và rủi ro
- Dự án còn tương đối mới, ít tính năng hơn các nền tảng lớn.
- License AGPL-3.0 (copyleft), cần tuân thủ nếu dùng làm dịch vụ/SaaS.
- Cần tự duy trì Postgres/Redis khi tự host.

## Dùng được cho code-ladder?
Có. Track apps: xây dựng ứng dụng chăm sóc khách hàng tự host; hữu ích cho pipeline video về ứng dụng web/backend.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: apps · Độ dài ước tính: 7 phút
- Tiêu đề: "Hệ thống chăm sóc khách hàng tự host với LibreDesk"
- Dàn ý:
  - Môi: Công cụ hỗ trợ khách hàng thương mại đắt tiền và khó tự host.
  - Hứa: LibreDesk là phần mềm chăm sóc khách hàng mã opensource, tự host, cho email/live chat/WhatsApp, phân phối dưới dạng một file nhị phân.
  - Giải thích với sơ đồ động: cuộc trò chuyện từ email/live chat/WhatsApp vào hộp thư chung → phân theo đội/tags → AI assistant/copilot hỗ trợ trả lời → báo cáo CSAT/SLA.
  - Code-demo: `docker compose up -d`, mở http://localhost:9000, đăng nhập System (theo README, chưa chạy thử thực tế).
  - So sánh: LibreDesk vs Zendesk (mã opensource tự host vs thương mại hosted).
  - Lỗi hay gặp: bỏ qua cài đặt Postgres/Redis, quên đặt mật khẩu hệ thống trước khi đăng nhập.
  - Chốt: LibreDesk phù hợp nhóm muốn hệ thống hỗ trợ khách hàng tự host, kiểm soát dữ liệu.
- Sơ đồ động cần v��: Kênh chat (email/live chat/WhatsApp) → hộp thư chung → phân công/tự động hóa → AI copilot → báo cáo.

## Nguồn
- https://github.com/abhinavxd/libredesk (README)
