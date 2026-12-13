# AlexsJones/llmfit

- Link: https://github.com/AlexsJones/llmfit
- Nhóm: local-llm · Ngôn ngữ: Rust · License: MIT
- Sao: 40,051 lúc 2026-12-13 · Release / commit mới nhất: v1.1.24 (2026-12-13)
- Đọc ngày: 2026-12-13

## Là gì
llmfit là công cụ terminal giúp bạn tìm ra các mô hình LLM mã mở mà phần cứng của mình có thể chạy thoải mái. Nó kiểm tra CPU, bộ nhớ hệ thống RAM, GPU(s), VRAM và cấu hình accelerator, sau đó gợi ý các mô hình trên các định dạng phân phối phổ biến (GGUF, AWQ, GPTQ, EXL2). llmfit có giao diện TUI tương tác, bảng quản trị web và REST API. (Nguồn: README repo)

## Vấn đề nó giải quyết
Người muốn chạy LLM cục bộ thường không biết mô hình nào vừa với dung lượng VRAM/RAM của máy, dẫn đến việc tải model quá lớn không chạy được. llmfit giải quyết bằng cách tự động sinh hình phần cứng và xếp hạng model phù hợp.

## Cách hoạt động
llmfit phát hiện phần cứng (RAM, CPU, GPU/VRAM, backend), sau đó điểm mỗi mẫu trong catalog trên bốn chiều: bộ nhớ vừa, tốc độ ước tính, chất lượng và độ dài ngữ cảnh. Ước tính tốc độ dựa trên mô hình băng thông bộ nhớ, căn cứ vào việc lấy mẫu thời gian chạy và đo lường cộng đồng thực tế. Các thành phần chính: bộ phát hiện phần cứng, engine tương thích mô hình, TUI và bảng web, REST API (`/api/v1/system`, `/api/v1/models`). Nguồn quan trọng: `src/`, `docs/how-it-works.md`.

Luồng: nhập phần cứng → quét catalog → điểm 4 chiều → xếp hạng → xuất ra TUI/web/JSON.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `brew install AlexsJones/llmfit/llmfit` (macOS/Linux)
- Hoặc `cargo build --release` từ nguồn
- `llmfit recommend` (xem phần cứng và model đề xuất)
- `llmfit recommend --json` (xuất JSON cho script/agent)

Yêu cầu: Rust cho việc build từ nguồn; macOS/Linux/Windows. Có thể chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có, chạy qua CPU nhưng chậm hơn và chỉ các model nhỏ vừa RAM.

## Ví dụ cụ thể
Input: `llmfit recommend --json`
Output (dạng JSON, rút gọn): danh sách model được xếp hạng theo fit, với tên, phân phối, ước tính bộ nhớ và tốc độ. Ví dụ chi tiết xem README mục Usage.

## So sánh
| llmfit | llama.cpp |
|--------|-----------|
| Chỉ khuyến nghị và xếp hạng model chạy được | Tự chạy và phục vụ model |
| Có TUI, web dashboard, REST API | Dùng dòng lệnh và server |
| Phù hợp khi chưa biết chọn model nào | Phù hợp khi đã có model và muốn chạy |

Dùng llmfit khi cần biết model nào vừa máy; dùng llama.cpp khi đã chọn model và muốn chạy.

## Hạn chế và rủi ro
- Kết quả là ƯớC TÍNH, không đo chính xác trừ khi chạy `llmfit bench`.
- License MIT, thường thì được dùng tự do.
- Không thay thế việc benchmark thực trên phần cứng của bạn.

## Dùng được cho code-ladder?
Có. Track llm: học cách chọn và đánh giá model LLM cục bộ trước khi chạy; hữu ích cho pipeline video về AI cục bộ và làm việc với agent.

## Ý tưởng video
- Loại: tech · Level: L1 · Track: llm · Độ dài ước tính: 7 phút
- Tiêu đề: "Chọn LLM chạy được trên máy của bạn với llmfit"
- Dàn ý:
  - Môi: Bạn muốn chạy AI local nhưng không biết model nào vừa máy.
  - Hứa: llmfit quét phần cứng và xếp hạng model phù hợp trong vài giây.
  - Giải thích với sơ đồ động: luồng phát hiện phần cứng → điểm 4 chiều → xếp hạng model.
  - Code/demo: chạy `llmfit recommend --json`, đọc kết quả JSON.
  - So sánh: llmfit vs llama.cpp (khuyến nghị vs chạy thực tế).
  - Lỗi hay gặp: bỏ qua ước tính bộ nhớ, tải model quá lớn không vừa VRAM.
  - Chốt: Dùng llmfit để chọn, dùng engine chạy (llama.cpp/vLLM/Ollama) để chạy.
- Sơ đồ động cần vẽ: Luồng phần cứng nhập vào, các chỉ số (RAM/VRAM) chấm điểm catalog, danh sách model xếp hạng ra.

## Nguồn
- https://github.com/AlexsJones/llmfit (README)
