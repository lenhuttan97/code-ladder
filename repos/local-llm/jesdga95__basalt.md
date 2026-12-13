# jesdga95/basalt

- Link: https://github.com/jesdga95/basalt
- Nhóm: local-llm · Ngôn ngữ: C++ · License: MIT
- Sao: 6,667 lúc 2026-12-13 · Release / commit mới nhất: v0.7.3 (2026-12-11)
- Đọc ngày: 2026-12-13

## Là gì
Basalt là engine inference LLM cục bộ cho nhiều mô hình lớn (Qwen3.8-Flash-Next, DeepSeek-V4.1-Flash, Qwen4-35B-A3B, Gemma 4 và hơn nữa). Nó chạy trên GPU NVIDIA Blackwell (sm_120) trên Linux và Windows x64, và trên Blackwell tích hợp của DGX Spark và RTX Spark. Những gì không vừa trong VRAM (các expert của mô hình MoE) đặt vào bộ nhớ hệ thống, và có thể dùng thêm nhiều GPU. Server nói API OpenAI và Anthropic. (Nguồn: README repo)

## Vấn đề nó giải quyết
Chạy mô hình LLM hiện đại lớn cần GPU mới nhất và tối ưu để đạt tốc độ chấp nhận được, đặc biệt là các mô hình MoE lớn hơn dung lượng VRAM của một con GPU.

## Cách hoạt động
Người dùng tải pack mô hình (.basalt) từ Hugging Face, viết `basalt_config.json` liệt kê model, alias, GPU, kích thước KV và context, rồi chạy `basalt serve --config basalt_config.json`. Server lắng nghe trên cổng (mặc định 8080), và client gọi API `POST /v1/chat/completions`. Các file nguồn quan trọng: `bin/basalt`, `docs/models/`, `docs/configuration/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Giải nén bản prebuilt từ GitHub Releases, rồi `uv sync` trong thư mục server
- `bin/basalt doctor` (kiểm tra driver, GPU, cuBLAS, gói Python)
- Tải pack model: `hf download jesdga/Qwen4-35B-A3B-Basalt Qwen4-35B-A3B-NVFP4.basalt --local-dir models`
- Viết `basalt_config.json`, rồi `bin/basalt serve --config basalt_config.json`
- Gửi tin nhắn qua curl đến `http://127.0.0.1:8080/v1/chat/completions`

Yêu cầu: GPU NVIDIA Blackwell (compute capability 12.0), driver R580+, CUDA 13 toolkit, CMake 3.30+/Ninja/GCC 13 nếu build từ nguồn. KHÔNG chạy được trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — bắt buộc GPU Blackwell.

## Ví dụ cụ thể
Input (curl):
```json
{"model":"qwen4","messages":[{"role":"user","content":"Reply with the word ready."}],"max_tokens":32,"reasoning_effort":"none"}
```
Output (rút gọn): JSON chứa `choices[0].message.content` là câu trả lời từ model.

## So sánh
| Basalt | llama.cpp |
|--------|-----------|
| Tối ưu riêng cho GPU NVIDIA Blackwell | Chạy trên nhiều loại CPU/GPU |
| Yêu cầu Blackwell mới | Chạy được trên phần cứng cũ hơn |
| API OpenAI/Anthropic, pack .basalt | API tương tự, file GGUF |

Dùng Basalt khi có GPU Blackwell và muốn tối đa hóa tốc độ inference; dùng llama.cpp khi phần cứng không phải Blackwell.

## Hạn chế và rủi ro
- Chỉ chạy được trên GPU NVIDIA Blackwell mới; không chạy trên GPU cũ hoặc chỉ CPU.
- License MIT, dùng được tự do.
- Cần CUDA 13 toolkit, khá mới, có thể khó cài trên hệ thống cũ.

## Dùng được cho code-ladder?
Có. Track llm: chạy inference LLM cục bộ trên GPU Blackwell; hữu ích cho pipeline video về AI cục bộ, nhưng phần cứng yêu cầu cao.

## Ý tưởng video
- Loại: tech · Level: L3 · Track: llm · Độ dài ước tính: 8 phút
- Tiêu đề: "Chạy inference LLM trên GPU Blackwell với Basalt"
- Dàn ý:
  - Môi: Model lớn cần GPU mới và tối ưu để chạy nhanh.
  - Hứa: Basalt dùng GPU Blackwell để inference các mô hình MoE lớn với tốc độ cao.
  - Giải thích với sơ đồ động: luồng từ pack model (.basalt) → server basalt serve → API /v1/chat/completions.
  - Code/demo: viết basalt_config.json, chạy `basalt serve`, curl gửi tin nhắn.
  - So sánh: Basalt vs llama.cpp (tối ưu Blackwell vs chạy đa nền tảng).
  - Lỗi hay gặp: thiếu driver R580/CUDA 13, pack model không khớp phiên bản server.
  - Chốt: Basalt là lựa chọn nếu bạn sở hữu GPU Blackwell mới.
- Sơ đồ động cần vẽ: Pack model → file cấu hình → server → phản hồi API cho client.

## Nguồn
- https://github.com/jesdga95/basalt (README)
