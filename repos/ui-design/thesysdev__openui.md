# thesysdev/openui

- Link: https://github.com/thesysdev/openui
- Nhóm: ui-design · Ngôn ngữ: TypeScript · License: MIT
- Sao: 23,323 lúc 2026-12-13 · Release / commit mới nhất: @openuidev/dashboard-library@1.2.0 (2026-12-11)
- Đọc ngày: 2026-12-13

## Là gì
OpenUI là framework Generative UI full-stack, không lệ thuộc framework, được xây dựng xung quanh một ngôn ngữ gọn gàng, ưu tiên streaming gọi là OpenUI Lang. Lõi không lệ thuộc framework chạy các runtime đầu tiên cho React, Vue, Svelte, Angular, SwiftUI và Jetpack Compose, và `@openuidev/channels` hiển thị cùng đầu ra như các thông điệp tương tác gốc trong Slack, Microsoft Teams, Discord, Telegram và WhatsApp. React thêm thư viện thành phần có sẵn và giao diện chat sẵn dùng. OpenUI Lang dùng tối đa 67% ít token hơn JSON. (Nguồn: README repo)

## Vấn đề nó giải quyết
Đầu ra của mô hình ngôn ngữ thường chỉ là văn bản, khó tạo giao diện có cấu trúc và stream trực tiếp khi token đến. OpenUI cho phép định nghĩa thành phần, tạo hướng dẫn mô hình từ thư viện thành phần và hiển thị giao diện cấu trúc khi mô hình stream.

## Cách hoạt động
Thành phần định nghĩa những gì mô hình có thể tạo ra: (1) định nghĩa/tái sử dụng thư viện thành phần; (2) tạo system prompt từ thư viện đó; (3) gửi prompt đến mô hình; (4) stream đầu ra OpenUI Lang trở về client; (5) hiển thị đầu ra tiến bộ qua Renderer. Các gói chính: `@openuidev/lang-core` (phân tích/framework-agnostic), `@openuidev/react-lang`, `@openuidev/react-ui`, `@openuidev/vue-lang`, `@openuidev/svelte-lang`, `@openuidev/angular-lang`, `@openuidev/channels` (Slack/Teams/Discord/Telegram/WhatsApp), `@openuidev/cli`, v.v. Nguồn quan trọng: `packages/`, `docs/`, `benchmarks/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `npx @openuidev/cli@latest create --name genui-chat-app`
- Ví dụ: `npm install @openuidev/react-lang @openuidev/react-ui` (React app với OpenUI rendering)
- `npm install @openuidev/lang-core` (backend/Edge không lệ thuộc framework)
- `npm install @openuidev/channels` (bot Slack/Teams/Discord/Telegram/WhatsApp)
Yêu cầu: Node.js. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là framework web, không cần GPU).

## Ví dụ cụ thể
Scaffold app React với OpenUI rendering và các thành phần có sẵn. Sau đó tạo system prompt từ thư viện thành phần, gửi đến mô hình, stream OpenUI Lang và hiển thị giao diện tiến bộ. Ví dụ chi tiết xem README mục Quick Start và Packages.

## So sánh
| OpenUI | Vercel AI json-render |
|--------|-----------------------|
| OpenUI Lang tối đa 67% ít token hơn JSON | JSON điển hình |
| Có streaming renderer cho nhiều nền tảng (React/Vue/Svelte/Angular/SwiftUI/Compose) | Chủ yếu web |
| Có chat UI và thu thập dữ liệu có sẵn | Ít tính năng giao diện hơn |

Dùng OpenUI khi muốn tạo giao diện sinh từ mô hình và stream trực tiếp trên nhiều nền tảng; dùng Vercel AI json-render khi chỉ cần JSON đơn giản trên web.

## Hạn chế và rủi ro
- Đầu ra giao diện bị hạn chế bởi thành phần đã đăng ký.
- License MIT, dùng được tự do.
- Cần hiểu OpenUI Lang để tối đa hóa.

## Dùng được cho code-ladder?
Có. Track react: xây dựng giao diện sinh từ AI trong React và các framework khác; hữu ích cho pipeline video về AI và giao diện.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: react · Độ dài ước tính: 8 phút
- Tiêu đề: "Giao diện sinh từ AI stream theo OpenUI Lang"
- Dàn ý:
  - Môi: Đầu ra mô hình thường chỉ là văn bản, khó tạo giao diện có cấu trúc stream trực tiếp.
  - Hứa: OpenUI cho phép mô hình tạo giao diện cấu trúc và stream trực tiếp trong React/Vue/Svelte/Angular/SwiftUI/Jetpack Compose qua OpenUI Lang.
  - Giải thích với sơ đồ động: thư viện thành phần → system prompt → mô hình stream OpenUI Lang → Renderer vẽ giao diện tiến bộ.
  - Code-demo: `npx @openuidev/cli@latest create --name genui-chat-app`, rồi cài `@openuidev/react-lang @openuidev/react-ui` (theo README, chưa chạy thử thực tế).
  - So sánh: OpenUI vs Vercel AI json-render (ít token hơn, nhiều nền tảng hơn vs JSON điển hình).
  - Lỗi hay gặp: dùng thành phần chưa đăng ký trong thư viện, không hiểu cú pháp OpenUI Lang.
  - Chốt: OpenUI phù hợp khi muốn giao diện sinh từ AI stream trực tiếp và đi kèm các thành phần đã định nghĩa.
- Sơ đồ động cần vẽ: Thư viện thành phần → system prompt → mô hình → luồng OpenUI Lang → Renderer → giao diện trực tiếp.

## Nguồn
- https://github.com/thesysdev/openui (README)
