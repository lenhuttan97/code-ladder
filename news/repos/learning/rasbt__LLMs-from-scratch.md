# rasbt/LLMs-from-scratch

- Link: https://github.com/rasbt/LLMs-from-scratch
- Nhóm: learning · Ngôn ngữ: Python (Jupyter Notebook) · License: Apache-2.0 (`LICENSE.txt`; GitHub hiện "Other")
- Sao: 109,968 lúc 2026-12-14 · Release / commit mới nhất: không có release; push 2026-12-10
- Đọc ngày: 2026-12-14

## Là gì
Repo code chính thức của sách *Build a Large Language Model (From Scratch)* (Sebastian Raschka, Manning, ISBN 9781633437166). Người đọc tự viết một LLM kiểu GPT bằng PyTorch, từng bước: xử lý text, attention, mô hình GPT, pretrain, finetune phân loại, finetune làm theo chỉ dẫn. Không dùng thư viện LLM ngoài. (Nguồn: README repo)

## Vấn đề nó giải quyết
Phần lớn tài liệu LLM hoặc chỉ dạy gọi API, hoặc là paper khó đọc. Repo này đi giữa: code đủ nhỏ để đọc hết, chạy được trên laptop, mà vẫn đúng các bước làm mô hình lớn.

## Cách hoạt động
Mỗi chương một thư mục `chNN/01_main-chapter-code/` gồm notebook chính, file `.py` tóm tắt và lời giải bài tập:
- Ch 2 `ch02.ipynb`, `dataloader.ipynb`: tokenizer, BPE, sliding window.
- Ch 3 `ch03.ipynb`, `multihead-attention.ipynb`: self-attention → causal → multi-head.
- Ch 4 `gpt.py`: ráp GPT.
- Ch 5 `gpt_train.py`, `gpt_generate.py`: pretrain, sinh text, nạp trọng số GPT-2.
- Ch 6–7: finetune phân loại spam, finetune theo chỉ dẫn, chấm bằng Ollama.
- Phụ lục: PyTorch nhập môn (A), vòng train nâng cao (D), LoRA (E).
- Bonus: KV cache, GQA, MLA, MoE, sliding-window attention, đổi GPT sang Llama, BPE tự viết.
CI chạy test trên Linux, Windows, macOS bằng `uv`.

```mermaid
flowchart LR
  T[text] --> TK[tokenizer BPE] --> E[embedding + position]
  E --> A[multi-head attention xN] --> G[GPT model]
  G --> P[pretrain] --> F1[finetune phân loại]
  P --> F2[finetune chỉ dẫn]
```

## Cài đặt và dùng thử
Từ README (chưa chạy thử): `git clone --depth 1 https://github.com/rasbt/LLMs-from-scratch.git`, hướng dẫn môi trường trong `setup/README.md`. README nói code các chương chính chạy được trên laptop thường, tự dùng GPU nếu có. Máy này (CPU 16 nhân, 30 GB RAM, không GPU rời): đủ cho Ch 2–6; Ch 7 finetune sẽ chậm (chưa xác minh thời gian).

## Ví dụ cụ thể
Ch 3: từ một câu 6 token, tính ma trận attention 6×6, thêm mask tam giác để token không nhìn về sau, rồi gộp nhiều head. Output: tensor context vector cùng kích thước đầu vào (theo `ch03.ipynb`).

## So sánh
| LLMs-from-scratch | jingyaogong/minimind | karpathy/nanoGPT |
|---|---|---|
| Sách + notebook, từng bước có giải thích | Train mô hình ~64M từ đầu, chi phí thấp | Code train GPT gọn, ít giải thích |
| Đi từ tokenizer tới finetune | Có cả pretrain, SFT, RLHF | Tập trung pretrain |
| Chạy laptop | Cần GPU để train thật | Cần GPU để train thật |

Dùng LLMs-from-scratch làm xương sống bài học `llm` L2–L3. Dùng minimind cho bài L3–L4 về toàn bộ quy trình train.

## Hạn chế và rủi ro
- Lời giải thích đầy đủ nằm trong sách (trả phí); repo chỉ có code và comment.
- Notebook không phải cấu trúc `code/` có test của code-ladder: khi dùng phải viết lại ví dụ nhỏ kèm `pytest`, ghi URL vào `sources`.
- Apache-2.0 cho phép dùng lại code, phải giữ thông báo license; không copy nội dung sách.

## Dùng được cho code-ladder?
Có, là nguồn bài giảng chính cho track `llm` L2–L3 (tokenizer, attention, GPT, finetune, LoRA). Kết hợp với Manim để làm sơ đồ động attention và softmax.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 12 phút
- Tiêu đề: "Attention là gì? Tự viết bằng 30 dòng PyTorch"
- Dàn ý:
  - Mồi: mỗi chữ ChatGPT viết ra đều "nhìn lại" mọi chữ trước nó.
  - Hứa: tự viết cơ chế đó.
  - Giải thích với sơ đồ động: Q, K, V; tích vô hướng; softmax; mask tam giác.
  - Code/demo: self-attention → causal → multi-head, chạy trên 6 token.
  - So sánh: attention vs RNN đọc tuần tự.
  - Lỗi hay gặp: quên chia `sqrt(d_k)`, mask sai chiều.
  - Chốt: GPT là attention xếp chồng.
- Sơ đồ động cần vẽ: ma trận attention 6×6 sáng dần theo softmax, mask che nửa trên.

## Nguồn
- https://github.com/rasbt/LLMs-from-scratch (README, `LICENSE.txt`)
- http://mng.bz/orYv (trang sách ở Manning)
