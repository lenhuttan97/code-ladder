# Roadmap: llm/core

- Track: `llm/core`
- Học trước: `python/core` L2
- Nhóm: `llm` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `llm/core`)
- Nguồn chính:
  - https://github.com/rasbt/LLMs-from-scratch
  - https://huggingface.co/docs/transformers/index
  - https://platform.openai.com/docs/guides/chat
  - https://docs.anthropic.com/claude/docs
  - https://python.langchain.com/docs/introduction/
  - https://pinecone.io/docs/
  - https://pytorch.org/tutorials/
  - https://ollama.com/docs

Track `llm/core` là track lõi; các track framework (ví dụ RAG, agent) sẽ tách sau khi viết chi tiết. Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `tokens-and-embeddings` — Token và embedding | Giải thích token, tokenizer, vector nhúng (embedding) | python/core#020–037 | Build a Large Language Model (From Scratch) 1st ed. ch. 2; Hands-On Large Language Models 1st ed. ch. 2; https://huggingface.co/docs/transformers/index |
| 002 | `tokenizer-practice` — Thực hành tokenizer | Chia văn bản thành token bằng tokenizer của Hugging Face | 001 | Build a Large Language Model (From Scratch) 1st ed. ch. 2; https://huggingface.co/docs/transformers/index |
| 003 | `call-model-api` — Gọi API mô hình | Gọi API mô hình (OpenAI/Anthropic), đọc phản hồi | 001 | https://platform.openai.com/docs/guides/chat |
| 004 | `prompting` — Prompt | Viết prompt rõ ràng, few-shot, system message | 003 | AI Engineering 1st ed. ch. 5; Hands-On Large Language Models 1st ed. ch. 6; https://docs.anthropic.com/claude/docs |
| 005 | `simple-eval` — Đánh giá đầu ra đơn giản | Đánh giá câu trả lời mô hình bằng quy tắc đơn giản | 004 | AI Engineering 1st ed. ch. 3–4; https://docs.anthropic.com/claude/docs |
| 006 | `ollama-local` — Chạy mô hình cục bộ bằng Ollama | Tải và chạy mô hình mở cục bộ bằng Ollama | 003 | https://ollama.com/docs |
| 007 | `context-window` — Cửa sổ ngữ cảnh (context window) | Giải thích giới hạn token đầu vào/ra, chi phí theo token | 003 | https://platform.openai.com/docs/guides/chat |
| 008 | `model-cards` — Model cards | Đọc và hiểu model cards (năng lực, giới hạn, sai biệt) | 001 | https://huggingface.co/docs/transformers/index |
| 009 | `mini-project-simple-chatbot` — Mini-project: chatbot đơn giản | Dùng gọi API, prompt, đánh giá để xây chatbot đơn giản | 003, 004, 005, 006 | https://platform.openai.com/docs/guides/chat |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 010 | `text-splitting` — Chia văn bản | Chia văn bản lớn thành chunks cho RAG | 001 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://python.langchain.com/docs/introduction/ |
| 011 | `vector-search` — Tìm kiếm vector | Lưu và tra cứu embedding bằng vector DB (Pinecone) | 001, 010 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://pinecone.io/docs/ |
| 012 | `rag-citations` — RAG với trích dẫn | Xây pipeline RAG, trích dẫn nguồn trả lời | 010, 011 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://python.langchain.com/docs/introduction/ |
| 013 | `tool-calling` — Gọi công cụ (tool calling) | Dùng mô hình để gọi công cụ ngoài (API, cơ sở dữ liệu) | 003 | https://platform.openai.com/docs/guides/chat |
| 014 | `embedding-comparison` — So sánh embedding | So sánh các mô hình embedding (kích thước, chất lượng tra cứu) | 001 | https://huggingface.co/docs/transformers/index |
| 015 | `semantic-search` — Tìm kiếm ngữ nghĩa | Xây tìm kiếm ngữ nghĩa thay vì từ khóa bằng embedding | 011, 014 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://pinecone.io/docs/ |
| 016 | `eval-with-test` — Đánh giá có test | Viết test tự động đánh giá chất lượng câu trả lời | 005 | AI Engineering 1st ed. ch. 3–4; https://python.langchain.com/docs/introduction/ |
| 017 | `mini-project-rag-doc` — Mini-project: chatbot trả lời từ tài liệu | Dùng RAG, vector search, trích dẫn, tool calling để xây chatbot trả lời từ tài liệu | 010, 011, 012, 013, 016 | https://pinecone.io/docs/ |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 018 | `basic-finetuning` — Fine-tuning cơ bản | Huấn luyện lại mô hình nhỏ bằng LoRA/QLoRA | 001 | Build a Large Language Model (From Scratch) 1st ed. ch. 6–7; AI Engineering 1st ed. ch. 7; https://github.com/rasbt/LLMs-from-scratch |
| 019 | `cost-latency-caching` — Chi phí, độ trễ, caching | Ước lượng chi phí, đo độ trễ, dùng cache cho câu trả lời | 003 | https://platform.openai.com/docs/guides/chat |
| 020 | `safety-and-prompt-injection` — An toàn và prompt injection | Phòng chống prompt injection, ràng buộc đầu ra, an toàn mô hình | 004 | AI Engineering 1st ed. ch. 5; https://docs.anthropic.com/claude/docs |
| 021 | `structured-output` — Kết xuất có cấu trúc | Ép mô hình trả về JSON, schema có ràng buộc | 003 | https://platform.openai.com/docs/guides/chat |
| 022 | `quantization` — Lượng hóa mô hình | Giảm kích thước mô hình bằng quantization (INT4, INT8) | 001 | AI Engineering 1st ed. ch. 7; https://github.com/rasbt/LLMs-from-scratch |
| 023 | `batch-inference` — Dự đoán批量 (batch inference) | Chạy dự đoán_batch cho nhiều prompt cùng lúc | 019 | https://pytorch.org/tutorials/ |
| 024 | `agent-basics` — Nền tảng agent | Xây agent đơn giản có khả năng lập kế hoạch và gọi công cụ | 013, 021 | https://python.langchain.com/docs/introduction/ |
| 025 | `mini-project-agent` — Mini-project: agent gọi công cụ | Dùng agent, tool calling, structured output để xây agent thực dụng | 018, 019, 020, 021, 024 | https://python.langchain.com/docs/introduction/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 026 | `transformer-from-scratch` — Kiến trúc transformer và attention từ đầu | Viết transformer, self-attention từ đầu bằng PyTorch | 001 | Build a Large Language Model (From Scratch) 1st ed. ch. 3–4; Hands-On Large Language Models 1st ed. ch. 3; https://github.com/rasbt/LLMs-from-scratch |
| 027 | `train-small-model` — Huấn luyện mô hình nhỏ | Huấn luyện mô hình ngôn ngữ nhỏ từ đầu hoặc pretrain | 026 | https://github.com/rasbt/LLMs-from-scratch |
| 028 | `pytorch-training` — Huấn luyện bằng PyTorch | Vòng lặp huấn luyện, loss, optimizer, đánh giá | 027 | https://pytorch.org/tutorials/ |
| 029 | `llm-tradeoffs` — Đánh giá trade-off mô hình | So sánh kích thước mô hình, chi phí, độ trễ, chất lượng | 019 | https://github.com/rasbt/LLMs-from-scratch |
| 030 | `rlhf-basics` — Nền tảng RLHF | Giải thích Reinforcement Learning from Human Feedback | 020 | Nathan Lambert, *Reinforcement Learning from Human Feedback* (arXiv 2504.12501); https://rlhfbook.com/; https://github.com/rasbt/LLMs-from-scratch |
| 031 | `model-merging` — Hợp nhất mô hình | Kết hợp các mô hình đã fine-tune khác nhau | 018 | https://github.com/rasbt/LLMs-from-scratch |
| 032 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích transformer hoặc RAG cho người mới | 026, 029 | https://github.com/rasbt/LLMs-from-scratch |

## Đối chiếu từ roadmap/llm/core.md (khung cũ)

| Khung cũ | Chủ đề | → llm/core# | Ghi chú |
|---|---|---|---|
| L1 | token và embedding; gọi API mô hình; prompt; đánh giá đầu ra đơn giản | 001–008 | Đánh số, thêm context-window 007, model-cards 008, mini-project 009 |
| L2 | RAG (chia văn bản, vector search, trích dẫn); tool calling; đánh giá có test | 010–017 | Đánh số, thêm embedding-comparison 014, semantic-search 015, mini-project 017 |
| L3 | fine-tuning cơ bản; chi phí, độ trễ, caching; an toàn và prompt injection | 018–021 | Đánh số, thêm structured-output 021, quantization 022, batch-inference 023, agent-basics 024, mini-project 025 |
| L4 | kiến trúc transformer và attention từ đầu; huấn luyện mô hình nhỏ; dạy lại | 026–028 | Đánh số, thêm llm-tradeoffs 029, rlhf-basics 030, model-merging 031, capstone 032 |

Bài mới (không có trong khung cũ): context-window (007), model-cards (008), embedding-comparison (014), semantic-search (015), structured-output (021), agent-basics (024), quantization (022), batch-inference (023), llm-tradeoffs (029), rlhf-basics (030), model-merging (031), tất cả mini-project (009, 017, 025) và capstone 032. Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3, `docs/specs/2026-12-18-youtube-curriculum-research.md` mục 3.1.