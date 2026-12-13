# BaaRai/ARTEX

- Link: https://github.com/BaaRai/ARTEX
- Nhóm: security · Ngôn ngữ: Go · License: AGPL-3.0
- Sao: 39,908 lúc 2026-12-13 · Release / commit mới nhất: v0.7.1 (2026-12-01)
- Đọc ngày: 2026-12-13

## Là gì
ARTEX là nền tảng kiểm tra thâm nhập tự chủ (penetration testing), tự host, nhiều agent. Không phải là bao bọc chat xung quanh máy quét: planner chia mục tiêu thành các intent, worker thực thi chúng bằng các công cụ thực tế, và kết quả được ghi vào hai đồ thị liên kết: một đồ thị về những gì bạn biết về mục tiêu, một đồ thị về tiến độ kiểm tra. Mọi phát hiện có thể kèm theo lưu lượng yêu cầu/phản hồi chứng minh nó, và mọi hành động tự chủ đều trải qua quy tắc phạm vi, cổng phê duyệt và ngân sách. (Nguồn: README repo)

## Vấn đề nó giải quyết
Kiểm tra thâm nhập thường đòi hỏi người thao tác sử dụng nhiều công cụ phân mảnh và thủ công; ARTEX muốn tự động hóa quy trình kiểm tra với agent và lưu lại bằng chứng cho mọi phát hiện.

## Cách hoạt động
Planner chia mục tiêu thành intents, worker thực thi bằng công cụ thật, kết quả ghi vào hai đồ thị liên kết (asset graph: những gì tồn tại; exploration graph: những gì đã thử, kết quả và tại sao). Có proxy ghi chép lưu lượng MITM và tiện ích mở rộng trình duyệt để ghi lại traffic thực. Mọi phát hiện gắn với yêu cầu/phản hồi chính xác. Hành động tự chủ trải qua scope/deny gates, token và turn budgets, target noise governor. Tự host, không lệ thuộc model (Anthropic/OpenAI-compatible, hoặc Ollama cục bộ). Nguồn quan trọng: `web/`, `go.mod`, `INSTALL.md`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `git clone https://github.com/BaaRai/ARTEX.git && cd ARTEX`
- `cp .env.example .env` (đặt POSTGRES_PASSWORD, ARTEX_RUNNER_TOKEN và tùy chọn khóa LLM)
- `docker compose build artex artex-runner`
- `docker compose --profile build-only build artex-worker artex-egress-proxy`
- `docker compose up -d` (khởi động PostgreSQL, panel và runner), mở http://localhost:8787
Yêu cầu: Docker, PostgreSQL. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (cần Docker).

## Ví dụ cụ thể
Sau khi cài, mở http://localhost:8787, lần đầu `/setup` hỏi mã thiết lập một lần in khi khởi động (`docker compose logs artex | grep "Setup token"`). Tạo task, chọn profile LLM, bật multi-LLM worker rotation, theo dõi findings trên giao diện web. Ví dụ chi tiết xem README mục Quick start.

## So sánh
| ARTEX | Burp Suite |
|-------|------------|
| Tự động hóa nhiều bước qua agent, tự host | Công cụ pentest thủ công mạnh mẽ, nhiều tính năng |
| Hai đồ thị liên kết + bằng chứng lưu lượng | Đánh giá thủ công qua proxy và quét |
| Model-agnostic, tự host | Bản thương mại cao cấp |

Dùng ARTEX khi muốn tự động hóa kiểm tra thâm nhập qua agent trên hệ thống được phép; dùng Burp Suite khi cần công cụ pentest thủ công đầy đủ tính năng.

## Hạn chế và rủi ro
- Công cụ kiểm tra thâm nhập (offensive), chỉ dùng trên hệ thống/mạng có phép bằng văn bản từ chủ sở hữu; có disclaimer pháp lý.
- License AGPL-3.0 (copyleft), cần tuân thủ nếu phân phối lại.
- Một số ảnh build-only (`artex-worker`, `artex-egress-proxy`) cần build riêng trước task đầu tiên.

## Dùng được cho code-ladder?
Không trực tiếp. Track security: công cụ tấn công pentest tự động, chỉ dùng trên hệ thống được phép; video không nên làm vì hướng về tấn công bước chi tiết.

## Ý tưởng video
- Không làm video: công cụ tự động kiểm tra thâm nhập, nội dung nhạy cảm về tấn công bảo mật và không có góc phòng thủ/học tập rõ ràng trong README; theo quy tắc, đánh "không làm video".

## Nguồn
- https://github.com/BaaRai/ARTEX (README)
