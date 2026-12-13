# jingyaogong/minimind

- Link: https://github.com/jingyaogong/minimind
- Nhóm: local-llm · Ngôn ngữ: Python · License: Apache 2.0
- Sao: 76,784 lúc 2026-12-13 · Release / commit mới nhất: v2 (2025-10-21)
- Đọc ngày: 2026-12-13

## Là gì
MiniMind là dự án mở nguyên From scratch để đào tạo một mô hình ngôn ngữ siêu nhỏ (~64M tham số) với chi phí rất thấp (khoảng 3 đồng, 2 giờ trên một GPU NVIDIA 3090 cho giai đoạn SFT 1 epoch). Nó mở toàn bộ cấu trúc cực tiểu của mô hình lớn và chuỗi huấn luyện đầy đủ: MoE, làm sạch dữ liệu, pretrain, SFT, LoRA, RLHF/DPO, RLAIF (PPO/GRPO/CISPO), Tool Use, Agentic RL, tự適 nghi suy nghĩ và distillation. Toàn bộ code cốt lõi dùng PyTorch gốc tự viết, không dựa vào thư viện cao cấp của bên thứ dung. (Nguồn: README repo)

## Vấn đề nó giải quyết
Mô hình LLM lớn thường có hàng tỷ tham số, khó đào tạo và khó hiểu bên trong; phần lớn người học chỉ biết dùng LoRA tinh chỉnh model sẵn, chưa từng thấy toàn bộ quy trình từ 0. MiniMind giúp người học từ hiểu từng dòng code, tự đào tạo một mô hình ngôn ngữ từ 0 đến 1 với chi phí thấp.

## Cách hoạt động
MiniMind dùng kiến trúc Transformer decoder-only (Dense + MoE), tokenizer tùy chỉnh (6.400 từ), pre-norm + RMSNorm, SwiGLU, RoPE. Quy trình: pretrain → SFT → LoRA/DPO/RLAIF → distillation, đồng thời cung cấp dữ liệu mở cho từng giai đoạn. Các file quan trọng: `model/model_minimind.py`, `trainer/train_pretrain.py`, `trainer/train_full_sft.py`, `trainer/train_lora.py`, `scripts/eval_llm.py`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `git clone --depth 1 https://github.com/jingyaogong/minimind && cd minimind && pip install -r requirements.txt`
- Tải model: `git clone https://huggingface.co/jingyaogong/minimind-3`
- Chạy inference: `python eval_llm.py --load_from ./minimind-3`
- Huấn luyện: `cd trainer && python train_pretrain.py`, rồi `python train_full_sft.py`

Yêu cầu: Python, PyTorch, CUDA khuyến nghị; chạy được trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có cho inference model nhỏ, nhưng huấn luyện thực tế rất chậm mà cần GPU.

## Ví dụ cụ thể
Input: `python eval_llm.py --weight full_sft` với câu hỏi "Giải thích什么 là machine learning"
Output (tóm tắt): "Machine learning là một công nghệ quan trọng của trí tuệ nhân tạo, qua đó máy tính học hỏi từ dữ liệu…" (xem chi tiết trong README mục Ví dụ).

## So sánh
| MiniMind | llama.cpp |
|----------|-----------|
| Đào tạo mô hình LLM từ 0 | Chạy (inference) mô hình sẵn có |
| Toàn bộ pipeline PyTorch tự viết | Dùng để chạy model GGUF |
| Phù hợp học tập hiểu nguyên lý LLM | Phù hợp khi đã có model và muốn chạy |

Dùng MiniMind khi muốn hiểu và đào tạo model nhỏ từ 0; dùng llama.cpp khi đã có model và chỉ cần chạy.

## Hạn chế và rủi ro
- Mô hình nhỏ (64M tham số) có kiến thức hạn chế, chỉ dùng để học, không phải cho production.
- License Apache 2.0, dùng được tự do.
- Huấn luyện cần GPU để đạt thời gian chấp nhận được; chỉ CPU sẽ rất chậm.

## Dùng được cho code-ladder?
Có. Track llm: rất phù hợp học cách đào tạo LLM từ 0 và hiểu từng thành phần; hữu ích cho pipeline video về AI cục bộ và làm việc với agent.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 8 phút
- Tiêu đề: "Đào tạo mô hình LLM siêu nhỏ từ không với MiniMind"
- Dàn ý:
  - Môi: Mô hình LLM lớn khó hiểu bên trong và đắt để đào tạo; người mới chưa từng thấy quy trình từ 0.
  - Hứa: MiniMind cho phép đào tạo một mô hình 64M tham số từ 0 với chi phí thấp, toàn bộ code PyTorch gốc.
  - Giải thích với sơ đồ động: pipeline tokenizer (6.400 từ) → pretrain → SFT → LoRA/DPO/RLAIF → xuất model.
  - Code/demo: `python eval_llm.py --weight full_sft` và hỏi mô hình (chưa chạy lệnh huấn luyện thực tế).
  - So sánh: MiniMind vs llama.cpp (đào tạo từ 0 vs chạy model sẵn).
  - Lỗi hay gặp: bỏ qua yêu cầu GPU cho huấn luyện, chọn dữ liệu không phù hợp.
  - Chốt: MiniMind phù hợp người mới muốn hiểu nguyên lý LLM qua việc tự đào tạo một model nhỏ.
- Sơ đồ động cần vẽ: Chuỗi huấn luyện pretrain → SFT → LoRA/DPO/RLAIF, với dữ liệu vào mỗi giai đoạn và model ra cuối.

## Nguồn
- https://github.com/jingyaogong/minimind (README)
