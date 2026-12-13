# jundot/omlx

- Link: https://github.com/jundot/omlx
- Nhóm: local-llm · Ngôn ngữ: Python · License: Apache 2.0
- Sao: 25,635 lúc 2026-12-13 · Release / commit mới nhất: v0.8.6rc2 (2026-12-13)
- Đọc ngày: 2026-12-13

## Là gì
oMLX là engine inference LLM tối ưu cho Mac, có continuous batching và lưu trữ KV phân cấp (tiered KV caching), quản lý trực tiếp từ thanh menu (menu bar). Nó giữ các model thường dùng trong bộ nhớ, auto-swap model nặng hơn khi cần, và cho phép thiết lập giới hạn context. Dành cho Apple Silicon (M1-M5), macOS 15.0+, Python 3.11-3.13. (Nguồn: README repo)

## Vấn đề nó giải quyết
Nhiều server LLM khiến người dùng phải chọn giữa sự thuận tiện và quyền kiểm soát; oMLX muốn gộp cả hai: pin model trong bộ nhớ, tự động hoán đổi model nặng, quản lý từ thanh menu, phù hợp cho công việc code thực tế với các tool như Claude Code.

## Cách hoạt động
App macOS hoặc CLI (`omlx start/stop/restart`) chạy server LLM cục bộ, có API tương thích OpenAI để kết nối OpenCode/Codex/Hermes Agent/Copilot/DeepSeek Harness. KV cache được lưu trên hai tầng: in-memory tier (nóng) và SSD tier (lạnh), cả hai vẫn có thể dùng lại khi ngữ cảnh thay đổi giữa cuộc trò chuyện. Nguồn quan trọng: `docs/`, `omlx/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Tải .dmg từ GitHub Releases, kéo vào Applications
- Hoặc `brew tap jundot/omlx https://github.com/jundot/omlx && brew install jundot/omlx/omlx`, rồi `omlx start`
- Tuỳ chọn cài native custom kernels (cần Xcode đầy đủ) cho mô hình GLM-5.2, MiniMax M3, Qwen3.5

Yêu cầu: macOS 15.0+ (Sequoia), Apple Silicon M1/M2/M3/M4/M5, Python 3.11-3.13. KHÔNG chạy được trên máy không phải Mac / không có Apple Silicon (CPU 16 nhân, 30 GB RAM thông thường không đủ, vì oMLX tùy thuộc unified memory của Apple Silicon).

## Ví dụ cụ thể
Sau `omlx start`, mở ứng dụng từ Applications, làm theo màn hình chào (thư mục model, khởi động server, tải model đầu tiên). Kết nối agent qua API OpenAI-compatible cục bộ. Ví dụ chi tiết xem README mục Quickstart và Integrations.

## So sánh
| oMLX | llama.cpp server |
|------|------------------|
| Chỉ Apple Silicon, quản lý từ menu bar | Chạy trên nhiều nền tảng, dòng lệnh |
| Tiered KV cache (RAM + SSD) | Quản lý cache đơn giản hơn |
| Dành cho Mac làm việc code thường | Dành cho mọi phần cứng |

Dùng oMLX khi dùng Mac Apple Silicon và muốn quản lý LLM từ thanh menu; dùng llama.cpp server khi cần chạy trên nhiều nền tảng khác.

## Hạn chế và rủi ro
- Chỉ chạy trên macOS Apple Silicon; máy Linux/Windows thông thường không dùng được.
- License Apache 2.0, dùng được tự do.
- Native custom kernels cần Xcode đầy đủ; không có thì một số model chạy chậm hơn nhiều.

## Dùng được cho code-ladder?
Có. Track llm: chạy LLM cục bộ trên Mac và kết nối agent; hữu ích cho pipeline video về AI cục bộ trên Mac.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 7 phút
- Tiêu đề: "Chạy LLM trên Mac từ thanh menu với oMLX"
- Dàn ý:
  - Môi: Muốn chạy LLM trên Mac mà không muốn sử dụng terminal phức tạp.
  - Hứa: oMLX quản lý server LLM từ thanh menu, có continuous batching và tiered KV cache.
  - Giải thích với sơ đồ động: model vào RAM/SSD tier, continuous batching xử lý nhiều request, kết nối agent qua API cục bộ.
  - Code/demo: cài oMLX (dmg hoặc brew), `omlx start`, chọn model, kết nối OpenCode.
  - So sánh: oMLX vs llama.cpp server (menu bar + tiered cache vs đa nền tảng).
  - Lỗi hay gặp: bỏ qua native custom kernels khiến một số model chạy rất chậm.
  - Chốt: oMLX là lựa chọn tiện lợi nhất cho người dùng Mac Apple Silicon.
- Sơ đồ động cần vẽ: Hai tier lưu trữ KV cache (in-memory nóng, SSD lạnh) và luồng request liên tục qua server.

## Nguồn
- https://github.com/jundot/omlx (README)
