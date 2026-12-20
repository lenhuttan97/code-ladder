# Roadmap: llm/core

- Track: `llm/core`
- Học trước: L0 không cần; từ L1 cần `python/core` L2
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

## L0 — Beginner
Mục tiêu bậc: hiểu AI tạo sinh làm được gì, không làm được gì, và dùng chatbot hiệu quả, có trách nhiệm. Bậc này không cần biết lập trình; video không có code, chỉ thêm demo Python nhỏ (thư viện chuẩn) khi cần.

Khung chính: AI Fluency 4D (Delegation, Description, Discernment, Diligence) của Rick Dakan, Joseph Feller và Anthropic, giấy phép CC BY-NC-SA 4.0 (diễn giải lại, ghi nguồn, không chép). Chỉ dùng các summary, handout và cheat sheet (CC BY-NC-SA 4.0). File `Framework_for_AI_Fluency_V_1.5.pdf` trong thư viện thực ra là v1.1 với giấy phép CC BY-NC-ND 4.0 (không cho tác phẩm phái sinh), nên không dùng làm nguồn diễn giải.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `what-is-generative-ai` — AI tạo sinh là gì | Phân biệt AI truyền thống và AI tạo sinh; nêu ba yếu tố làm nó bùng nổ (transformer 2017, dữ liệu, GPU) | — | AI Fluency DD1 handout "Understanding Generative AI"; AI Engineering 1st ed. ch. 1; Hands-On Large Language Models 1st ed. ch. 1 |
| 002 | `how-llm-works` — LLM hoạt động thế nào | Giải thích pretraining (đoán chữ kế tiếp), fine-tuning, deployment; demo đoán chữ kế tiếp bằng đếm từ | 001 | AI Fluency DD1 handout; Build a Large Language Model (From Scratch) 1st ed. ch. 1; Hands-On Large Language Models 1st ed. ch. 1–2 |
| 003 | `llm-limits` — Giới hạn của LLM | Nhận ra knowledge cutoff, hallucination, giới hạn context window, điểm yếu toán và suy luận | 002 | AI Fluency DD1 handout; AI Engineering 1st ed. ch. 2 |
| 004 | `ai-fluency-4d` — Khung 4D và Delegation | Kể bốn năng lực 4D, ba chế độ tương tác (automation, augmentation, agency); chia việc giữa người và AI | 003 | AI Fluency summary 1.2; Delegation summary 1.3; Key Terminology Cheat Sheet |
| 005 | `description-and-prompting` — Description và kỹ thuật prompt | Mô tả product, process, performance; dùng sáu kỹ thuật prompt | 004 | AI Fluency Description summary 1.5; DD2 handout "6 Techniques for Effective Prompt Engineering" |
| 006 | `discernment-and-diligence` — Đánh giá đầu ra và trách nhiệm | Đánh giá câu trả lời của AI, kiểm chứng, minh bạch việc dùng AI, chịu trách nhiệm khi chia sẻ | 005 | AI Fluency Diligence summary 1.8; Key Terminology Cheat Sheet |
| 007 | `project-ai-study-buddy` — Mini-project: học một chủ đề cùng chatbot | Dùng chatbot học một chủ đề theo 4D, ghi lại prompt và checklist kiểm chứng | 001–006 | AI Fluency summaries 1.2, 1.3, 1.5, 1.8; DD2 handout |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 008 | `tokens-and-embeddings` — Token và embedding | Giải thích token, tokenizer, vector nhúng (embedding) | python/core#020–037 | Build a Large Language Model (From Scratch) 1st ed. ch. 2; Hands-On Large Language Models 1st ed. ch. 2; https://huggingface.co/docs/transformers/index |
| 009 | `tokenizer-practice` — Thực hành tokenizer | Chia văn bản thành token bằng tokenizer của Hugging Face | 008 | Build a Large Language Model (From Scratch) 1st ed. ch. 2; https://huggingface.co/docs/transformers/index |
| 010 | `call-model-api` — Gọi API mô hình | Gọi API mô hình (OpenAI/Anthropic), đọc phản hồi | 008 | https://platform.openai.com/docs/guides/chat |
| 011 | `prompting` — Prompt | Viết prompt rõ ràng, few-shot, system message | 010 | AI Engineering 1st ed. ch. 5; Hands-On Large Language Models 1st ed. ch. 6; https://docs.anthropic.com/claude/docs |
| 012 | `simple-eval` — Đánh giá đầu ra đơn giản | Đánh giá câu trả lời mô hình bằng quy tắc đơn giản | 011 | AI Engineering 1st ed. ch. 3–4; https://docs.anthropic.com/claude/docs |
| 013 | `ollama-local` — Chạy mô hình cục bộ bằng Ollama | Tải và chạy mô hình mở cục bộ bằng Ollama | 010 | https://ollama.com/docs |
| 014 | `context-window` — Cửa sổ ngữ cảnh (context window) | Giải thích giới hạn token đầu vào/ra, chi phí theo token | 010 | https://platform.openai.com/docs/guides/chat |
| 015 | `model-cards` — Model cards | Đọc và hiểu model cards (năng lực, giới hạn, sai biệt) | 008 | https://huggingface.co/docs/transformers/index |
| 016 | `mini-project-simple-chatbot` — Mini-project: chatbot đơn giản | Dùng gọi API, prompt, đánh giá để xây chatbot đơn giản | 010, 011, 012, 013 | https://platform.openai.com/docs/guides/chat |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 017 | `text-splitting` — Chia văn bản | Chia văn bản lớn thành chunks cho RAG | 008 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://python.langchain.com/docs/introduction/ |
| 018 | `vector-search` — Tìm kiếm vector | Lưu và tra cứu embedding bằng vector DB (Pinecone) | 008, 017 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://pinecone.io/docs/ |
| 019 | `rag-citations` — RAG với trích dẫn | Xây pipeline RAG, trích dẫn nguồn trả lời | 017, 018 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://python.langchain.com/docs/introduction/ |
| 020 | `tool-calling` — Gọi công cụ (tool calling) | Dùng mô hình để gọi công cụ ngoài (API, cơ sở dữ liệu) | 010 | https://platform.openai.com/docs/guides/chat |
| 021 | `embedding-comparison` — So sánh embedding | So sánh các mô hình embedding (kích thước, chất lượng tra cứu) | 008 | https://huggingface.co/docs/transformers/index |
| 022 | `semantic-search` — Tìm kiếm ngữ nghĩa | Xây tìm kiếm ngữ nghĩa thay vì từ khóa bằng embedding | 018, 021 | AI Engineering 1st ed. ch. 6; Hands-On Large Language Models 1st ed. ch. 8; https://pinecone.io/docs/ |
| 023 | `eval-with-test` — Đánh giá có test | Viết test tự động đánh giá chất lượng câu trả lời | 012 | AI Engineering 1st ed. ch. 3–4; https://python.langchain.com/docs/introduction/ |
| 024 | `mini-project-rag-doc` — Mini-project: chatbot trả lời từ tài liệu | Dùng RAG, vector search, trích dẫn, tool calling để xây chatbot trả lời từ tài liệu | 017, 018, 019, 020, 023 | https://pinecone.io/docs/ |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 025 | `basic-finetuning` — Fine-tuning cơ bản | Huấn luyện lại mô hình nhỏ bằng LoRA/QLoRA | 008 | Build a Large Language Model (From Scratch) 1st ed. ch. 6–7; AI Engineering 1st ed. ch. 7; https://github.com/rasbt/LLMs-from-scratch |
| 026 | `cost-latency-caching` — Chi phí, độ trễ, caching | Ước lượng chi phí, đo độ trễ, dùng cache cho câu trả lời | 010 | https://platform.openai.com/docs/guides/chat |
| 027 | `safety-and-prompt-injection` — An toàn và prompt injection | Phòng chống prompt injection, ràng buộc đầu ra, an toàn mô hình | 011 | AI Engineering 1st ed. ch. 5; https://docs.anthropic.com/claude/docs |
| 028 | `structured-output` — Kết xuất có cấu trúc | Ép mô hình trả về JSON, schema có ràng buộc | 010 | https://platform.openai.com/docs/guides/chat |
| 029 | `quantization` — Lượng hóa mô hình | Giảm kích thước mô hình bằng quantization (INT4, INT8) | 008 | AI Engineering 1st ed. ch. 7; https://github.com/rasbt/LLMs-from-scratch |
| 030 | `batch-inference` — Dự đoán批量 (batch inference) | Chạy dự đoán_batch cho nhiều prompt cùng lúc | 026 | https://pytorch.org/tutorials/ |
| 031 | `agent-basics` — Nền tảng agent | Xây agent đơn giản có khả năng lập kế hoạch và gọi công cụ | 020, 028 | https://python.langchain.com/docs/introduction/ |
| 032 | `mini-project-agent` — Mini-project: agent gọi công cụ | Dùng agent, tool calling, structured output để xây agent thực dụng | 025, 026, 027, 028, 031 | https://python.langchain.com/docs/introduction/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 033 | `transformer-from-scratch` — Kiến trúc transformer và attention từ đầu | Viết transformer, self-attention từ đầu bằng PyTorch | 008 | Build a Large Language Model (From Scratch) 1st ed. ch. 3–4; Hands-On Large Language Models 1st ed. ch. 3; https://github.com/rasbt/LLMs-from-scratch |
| 034 | `train-small-model` — Huấn luyện mô hình nhỏ | Huấn luyện mô hình ngôn ngữ nhỏ từ đầu hoặc pretrain | 033 | https://github.com/rasbt/LLMs-from-scratch |
| 035 | `pytorch-training` — Huấn luyện bằng PyTorch | Vòng lặp huấn luyện, loss, optimizer, đánh giá | 034 | https://pytorch.org/tutorials/ |
| 036 | `llm-tradeoffs` — Đánh giá trade-off mô hình | So sánh kích thước mô hình, chi phí, độ trễ, chất lượng | 026 | https://github.com/rasbt/LLMs-from-scratch |
| 037 | `rlhf-basics` — Nền tảng RLHF | Giải thích Reinforcement Learning from Human Feedback | 027 | Nathan Lambert, *Reinforcement Learning from Human Feedback* (arXiv 2504.12501); https://rlhfbook.com/; https://github.com/rasbt/LLMs-from-scratch |
| 038 | `model-merging` — Hợp nhất mô hình | Kết hợp các mô hình đã fine-tune khác nhau | 025 | https://github.com/rasbt/LLMs-from-scratch |
| 039 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích transformer hoặc RAG cho người mới | 033, 036 | https://github.com/rasbt/LLMs-from-scratch |

## Đối chiếu từ roadmap/llm/core.md (khung cũ)

| Khung cũ | Chủ đề | → llm/core# | Ghi chú |
|---|---|---|---|
| L1 | token và embedding; gọi API mô hình; prompt; đánh giá đầu ra đơn giản | 008–015 | Đánh số, thêm context-window 014, model-cards 015, mini-project 016 |
| L2 | RAG (chia văn bản, vector search, trích dẫn); tool calling; đánh giá có test | 017–024 | Đánh số, thêm embedding-comparison 021, semantic-search 022, mini-project 024 |
| L3 | fine-tuning cơ bản; chi phí, độ trễ, caching; an toàn và prompt injection | 025–028 | Đánh số, thêm structured-output 028, quantization 029, batch-inference 030, agent-basics 031, mini-project 032 |
| L4 | kiến trúc transformer và attention từ đầu; huấn luyện mô hình nhỏ; dạy lại | 033–035 | Đánh số, thêm llm-tradeoffs 036, rlhf-basics 037, model-merging 038, capstone 039 |

Bài mới (không có trong khung cũ): toàn bộ bậc L0 (001–007, thêm 2026-12-20 theo khung AI Fluency 4D); context-window (014), model-cards (015), embedding-comparison (021), semantic-search (022), structured-output (028), agent-basics (031), quantization (029), batch-inference (030), llm-tradeoffs (036), rlhf-basics (037), model-merging (038), tất cả mini-project (016, 024, 032) và capstone 039. Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3, `docs/specs/2026-12-18-youtube-curriculum-research.md` mục 3.1.