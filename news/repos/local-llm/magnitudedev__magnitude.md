# magnitudedev/magnitude

- Link: https://github.com/magnitudedev/magnitude
- Nhóm: local-llm · Ngôn ngữ: Rust · License: Apache 2.0
- Sao: 18,791 lúc 2026-12-13 · Release / commit mới nhất: @magnitudedev/cli@0.3.29 (2026-12-13)
- Đọc ngày: 2026-12-13

## Là gì
Magnitude là engine inference mã mở trải các mô hình lớn qua GPU, RAM và SSD, cho phép chúng chạy trên Mac và PC hằng ngày. Nó hoạt động trên Apple Silicon, NVIDIA, AMD, Intel, hoặc chỉ CPU. Một cú kết nối Magnitude với agent bạn đang dùng (Pi, OpenCode, Hermes, Codex và hơn nữa) qua API tương thích OpenAI. (Nguồn: README repo)

## Vấn đề nó giải quyết
Các mô hình LLM lớn thường không vừa trong VRAM của một con GPU, và các engine hiện có thường sử dụng kernel chung cho tất cả chip, không tối ưu theo từng phần cứng. Magnitude giải quyết bằng cách chia model thành các expert (MoE) và lưu trên nhiều tầng (VRAM, RAM, SSD), đồng thời tối ưu kernel cho chip chính xác của bạn.

## Cách hoạt động
Magnitude chia mô hình thành các tier: VRAM giữ các lớp chung và các expert được dùng nhiều, RAM giữ tier tiếp theo, SSD giữ phần còn lại. Mỗi token, Magnitude dự đoán và prefetch các expert sắp cần từ SSD lên RAM rồi lên VRAM trước khi GPU cần. Nó tự biên dịch và tối ưu kernel cho từng model trên chip thực tế, và ghép mô hình với drafter speculative decoding phù hợp nhất. Kết nối agent qua API OpenAI-compatible. Nguồn quan trọng: `crates/`, `docs/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `curl -fsSL https://magnitude.dev/install.sh | sh` (macOS/Linux)
- Hoặc tải installer từ magnitude.dev/download (deb/rpm/dmg/exe)
- Sau đó chạy desktop app hoặc CLI, chọn model và kết nối agent qua API cục bộ

Yêu cầu: Apple Silicon, NVIDIA, AMD, Intel GPU, hoặc chỉ CPU; macOS/Linux/Windows. Có thể chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có qua CPU, nhưng chậm và chỉ phù hợp model nhỏ.

## Ví dụ cụ thể
Sau khi cài, Magnitude chạy server API OpenAI-compatible cục bộ. Bạn thiết lập OpenCode/Hermes trỏ đến `http://localhost:<port>/v1` và nhắn tin như dùng model cloud, nhưng toàn bộ xử lý ở máy mình. Ví dụ chi tiết xem README mục How it runs on everyday hardware và FAQ.

## So sánh
| Magnitude | Ollama |
|-----------|--------|
| Trải expert qua RAM/SSD, tối ưu kernel theo chip | Chạy model chủ yếu trong VRAM/RAM, ít tối ưu chip cụ thể |
| Kết nối agent một cú click qua API OpenAI | Cũng có API, giao diện đơn giản hơn |
| Miễn phí, mã mở, riêng tư (không token phí) | Miễn phí, mã mở |

Dùng Magnitude khi muốn chạy model lớn hơn bộ nhớ GPU bằng cách dùng RAM/SSD; dùng Ollama khi muốn einfache và chỉ cần model vừa VRAM.

## Hạn chế và rủi ro
- Stream dữ liệu mô hình từ SSD chỉ đọc, không gây mòn flash, nhưng cần NVMe nhanh (PCIe 5.0) để đạt tốc độ tốt.
- License Apache 2.0, dùng được tự do.
- VRAM cần chứa ít nhất các expert đang hoạt động; quá ít VRAM sẽ khiến chạy chậm do spill sang SSD.

## Dùng được cho code-ladder?
Có. Track llm: chạy inference LLM cục bộ trên phần cứng cá nhân; hữu ích cho pipeline video về AI cục bộ.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 8 phút
- Tiêu đề: "Chạy LLM lớn trên PC bình thường với Magnitude"
- Dàn ý:
  - Môi: Model LLM lớn không vừa vào VRAM của con GPU thường.
  - Hứa: Magnitude trải model qua GPU, RAM và SSD để chạy trên máy hằng ngày.
  - Giải thích với sơ đồ động: các tier VRAM → RAM → SSD và quá trình prefetch expert trước khi GPU cần.
  - Code/demo: cài Magnitude, kết nối OpenCode qua API cục bộ, nhắn tin.
  - So sánh: Magnitude vs Ollama (trải expert SSD vs chỉ chạy trong VRAM).
  - Lỗi hay gặp: dùng SSD chậm gây treo khi suyên spill expert, bỏ qua yêu cầu NVMe.
  - Chốt: Magnitude phù hợp khi có RAM/SSD dồi dào nhưng GPU VRAM hạn chế.
- Sơ đồ động cần vẽ: Ba tầng lưu trữ expert (VRAM, RAM, SSD) và mũi tên prefetch chuyên expert lên trước khi dùng.

## Nguồn
- https://github.com/magnitudedev/magnitude (README)
