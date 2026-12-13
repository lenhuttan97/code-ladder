# unslothai/unsloth

- Link: https://github.com/unslothai/unsloth
- Nhóm: local-llm · Ngôn ngữ: Python · License: Apache 2.0
- Sao: 83,791 lúc 2026-12-13 · Release / commit mới nhất: v0.1.934-beta (2026-12-12)
- Đọc ngày: 2026-12-13

## Là gì
Unsloth là ứng dụng desktop đầu tiên để chạy và huấn luyện mô hình. Hoạt động trên Windows, Linux, WSL và macOS. Hỗ trợ nhiều thiết lập GPU, NVIDIA, AMD, Intel GPU, CPU và backend Vulkan. Có thể chạy và đào tạo LLM, MLX, GGUF, NVFP4, FP8, diffusion, decision, embedding, audio models. Fine-tuning nhanh hơn 2 lần với ít hơn 70% VRAM mà không mất độ chính xác. `unsloth start` kết nối Claude Code/Codex và các agent khác đến model cục bộ bằng một lệnh. (Nguồn: README repo)

## Vấn đề nó giải quyết
Huấn luyện và điều chỉnh mô hình LLM lớn thường tốn rất nhiều VRAM và thời gian, và đòi hỏi phần cứng đắt tiền. Unsloth giúp tối ưu để đào tạo trên phần cứng thường và kết nối agent cục bộ.

## Cách hoạt động
Unsloth tối ưu kernel tự động theo chip thực tế khi tải mô hình, ghép mô hình với drafter speculative decoding phù hợp, và hỗ trợ fine-tuning LoRA/QLoRA/full/GRPO/DPO, xuất model thành GGUF/NVFP4/FP8. Có API tương thích OpenAI để kết nối agent. Lệnh `unsloth start claude --model ...` chạy Claude Code với model cục bộ. Nguồn quan trọng: `trainer/`, `docs/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `curl -fsSL https://unsloth.ai/install.sh | sh` (macOS/Linux/WSL)
- Hoặc `brew install --cask unsloth`, Docker, winget
- `unsloth start claude --model unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS`
- `unsloth start codex --lean` cho routine edits

Yêu cầu: NVIDIA/AMD/Intel GPU hoặc CPU, Vulkan backend; Windows/Linux/macOS. Có thể chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có cho chạy inference, nhưng huấn luyện thực tế cần GPU để nhanh.

## Ví dụ cụ thể
Input: `unsloth start claude --model unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS`
Output: Claude Code khởi động và sử dụng model Qwen cục bộ qua Unsloth, không cần API key cloud. Ví dụ chi tiết xem README mục Unsloth Start.

## So sánh
| Unsloth | Ollama |
|---------|--------|
| Chạy VÀ đào tạo/fine-tuning model | Chủ yếu chạy (inference) model |
| Tối ưu VRAM, fine-tuning nhanh hơn 2x | Dễ cài, ít cấu hình |
| Kết nối Claude Code/Codex qua `unsloth start` | API OpenAI-compatible |

Dùng Unsloth khi cần đào tạo/fine-tuning model cục bộ và kiệm VRAM; dùng Ollama khi chỉ muốn chạy model nhanh.

## Hạn chế và rủi ro
- Huấn luyện thực tế vẫn cần GPU để đạt tốc độ chấp nhận được; chỉ CPU sẽ rất chậm.
- License Apache 2.0, dùng được tự do.
- Một số tính năng mới (cluster mode) còn đang preview.

## Dùng được cho code-ladder?
Có. Track llm: đào tạo và chạy LLM cục bộ, kết nối agent; hữu ích cho pipeline video về AI cục bộ.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 8 phút
- Tiêu đề: "Huấn luyện và chạy LLM cục bộ với Unsloth"
- Dàn ý:
  - Môi: Đào tạo LLM tốn nhiều VRAM và thời gian, khó làm trên máy thường.
  - Hứa: Unsloth fine-tuning nhanh hơn 2 lần, ít hơn 70% VRAM, không mất độ chính xác.
  - Giải thích với sơ đồ động: pipeline pretrain → SFT → LoRA/DPO/GRPO → xuất GGUF/NVFP4.
  - Code/demo: `unsloth start claude --model ...`, kết nối Claude Code với model cục bộ.
  - So sánh: Unsloth vs Ollama (đào tạo vs chỉ chạy).
  - Lỗi hay gặp: bỏ qua yêu cầu GPU cho huấn luyện, chọn quantization quá lớn.
  - Chốt: Unsloth phù hợp khi muốn fine-tuning model trên phần cứng có hạn.
- Sơ đồ động cần vẽ: Luồng chuẩn bị dữ liệu → fine-tuning (LoRA/QLA/DPO) → xuất model → kết nối agent.

## Nguồn
- https://github.com/unslothai/unsloth (README)
