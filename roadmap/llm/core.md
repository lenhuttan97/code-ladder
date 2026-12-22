# Roadmap: llm/core

- Track: `llm/core`
- Học trước: L0 không cần; L1 cần `python/core` L1 (`python/core#012–029`); từ L2 cần `python/core` L2
- Nhóm: `llm` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `llm/core`)
- Nguồn chính:
  - https://platform.claude.com/docs/en/home
  - https://developers.openai.com/api/docs/guides/text
  - https://modelcontextprotocol.io/docs/getting-started/intro
  - https://huggingface.co/learn/llm-course/chapter1/1
  - https://huggingface.co/docs/transformers/index
  - https://github.com/rasbt/LLMs-from-scratch
  - https://docs.pytorch.org/tutorials/
  - https://docs.ollama.com/

Track `llm/core` là track lõi; dạy ý tưởng bằng SDK gốc và Python thuần trước, framework (LangChain, LlamaIndex…) chỉ nhắc để so sánh. Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

Thứ tự: dùng AI (L0) → gọi mô hình trong code (L1) → RAG và agent (L2) → đưa lên production (L3) → bên trong mô hình (L4). Đánh giá (eval) có mặt từ L1 và lặp lại ở mỗi bậc.

Sách: tra chương theo chủ đề trong `~/Documents/myBooks/catalog/INDEX.md` trước khi viết bài. Không nêu tên sách có bản quyền trong bài và roadmap (luật "Sources" của `AGENTS.md`).

Tên API, tham số và mô hình đổi nhanh. Trước khi viết mỗi bài từ L1, đọc lại trang nguồn và ghi ngày kiểm tra.

Giấy phép nguồn: `rlhfbook.com` là CC BY-NC-SA 4.0, chỉ đọc để kiểm chứng, không diễn giải vào video kiếm tiền.

## L0 — Beginner
Mục tiêu bậc: hiểu AI tạo sinh làm được gì, không làm được gì, và dùng chatbot hiệu quả, có trách nhiệm. Bậc này không cần biết lập trình; video không có code, demo Python nhỏ (thư viện chuẩn) chỉ là phần tùy chọn.

Giấy phép: kênh sẽ bật kiếm tiền, trừ bài `#005` (Q chốt 2026-12-22). Bài đó diễn giải tài liệu AI Fluency nên giữ giấy phép CC BY-NC-SA 4.0, ghi tên tác giả, mở miễn phí; video dài và video ngắn của nó không bật kiếm tiền, không nhận tài trợ. Không dùng file `Framework_for_AI_Fluency_V_1.5.pdf` (CC BY-NC-ND 4.0, không cho diễn giải lại). Các bài L0 khác có thể nhắc tên 4D và trỏ về bài này, nhưng không diễn giải từ AI Fluency; chỉ dùng nguồn ở bảng dưới.

Trạng thái: bảy thư mục bài học hiện có vẫn theo bản cũ, số cũ và còn diễn giải từ AI Fluency. Thư mục `004-ai-fluency-4d` dùng lại được cho bài `#005`; các bài còn lại phải viết lại từ nguồn ở bảng dưới, đổi số và tách bài 006 cũ trước khi làm video.

Thứ tự làm video: `#002`, `#003`, `#005`, `#007`, `#010`, `#011`, rồi các bài còn lại. Thứ tự trong playlist vẫn theo số bài.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `what-is-generative-ai` — AI tạo sinh là gì | Phân biệt AI truyền thống và AI tạo sinh; biết AI tính xác suất rồi chọn; nêu ba yếu tố làm nó bùng nổ | — | https://cloud.google.com/learn/what-is-artificial-intelligence; https://developers.google.com/machine-learning/crash-course/classification/thresholding; https://arxiv.org/abs/1706.03762; https://github.com/microsoft/generative-ai-for-beginners |
| 002 | `how-llm-works` — LLM hoạt động thế nào | Giải thích token, vòng lặp đoán token kế tiếp, temperature ở mức khái niệm, ba giai đoạn pretraining, fine-tuning, deployment | 001 | https://developers.google.com/machine-learning/crash-course/llm; https://huggingface.co/docs/transformers/tokenizer_summary; https://huggingface.co/docs/transformers/generation_strategies |
| 003 | `llm-limits` — Vì sao AI bịa: giới hạn của LLM | Nhận ra knowledge cutoff, hallucination, giới hạn context window, điểm yếu toán và suy luận | 002 | https://arxiv.org/abs/2311.05232; https://arxiv.org/abs/2307.03172; https://platform.claude.com/docs/en/build-with-claude/context-windows |
| 004 | `choosing-ai-tools` — Chọn công cụ AI | Phân biệt mô hình trả lời nhanh và mô hình suy luận; biết tìm web, bộ nhớ, đọc file và agent làm gì; chọn công cụ theo việc và theo quyền riêng tư | 003 | https://developers.openai.com/api/docs/guides/reasoning; https://github.com/microsoft/generative-ai-for-beginners |
| 005 | `ai-fluency-4d` — Khung 4D: dùng AI thành thạo | Kể bốn năng lực Delegation, Description, Discernment, Diligence và ba cách làm việc với AI (automation, augmentation, agency); tự chấm một lần dùng AI của mình theo 4D | 004 | AI Fluency summary 1.2, 1.3, 1.5, 1.8; AI Fluency Key Terminology Cheat Sheet (Rick Dakan, Joseph Feller và Anthropic, CC BY-NC-SA 4.0) |
| 006 | `dividing-work-with-ai` — Chia việc giữa người và AI | Chọn việc nên giao cho AI, làm cùng AI, hoặc tự làm; nêu lý do theo rủi ro và khả năng kiểm tra lại | 005 | https://www.nist.gov/itl/ai-risk-management-framework; https://oecd.ai/en/ai-principles |
| 007 | `writing-prompts` — Viết prompt | Viết prompt có mục tiêu, ngữ cảnh, ví dụ, ràng buộc đầu ra; chia prompt thành đoạn và thẻ; sửa prompt qua từng vòng thử | 006 | https://aistudio.google.com/docs/prompting-strategies; https://developers.openai.com/api/docs/guides/prompt-engineering; https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices |
| 008 | `checking-ai-answers` — Kiểm tra câu trả lời của AI | Tìm chỗ dễ sai trong câu trả lời, kiểm chứng bằng nguồn ngoài, nhận ra nguồn bịa | 007 | https://arxiv.org/abs/2311.05232; https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations |
| 009 | `responsible-ai-use` — Dùng AI có trách nhiệm | Chọn dữ liệu được phép đưa vào AI, nói rõ vai trò của AI, chịu trách nhiệm khi chia sẻ | 008 | https://oecd.ai/en/ai-principles; https://www.nist.gov/itl/ai-risk-management-framework |
| 010 | `what-is-ai-agent` — AI agent là gì | Phân biệt chatbot và agent; giải thích vòng lặp suy nghĩ, dùng công cụ, xem kết quả; biết việc nào cần người duyệt | 006, 008 | https://cloud.google.com/discover/what-are-ai-agents; https://www.anthropic.com/research/building-effective-agents |
| 011 | `what-is-mcp` — MCP là gì (không code) | Giải thích vì sao AI cần một chuẩn chung để nối với công cụ và dữ liệu; nêu rủi ro khi cấp quyền (viết server ở #030) | 010 | https://modelcontextprotocol.io/docs/getting-started/intro |
| 012 | `project-ai-study-buddy` — Mini-project: học một chủ đề cùng chatbot | Học một chủ đề cùng AI: chia việc, để AI đặt câu hỏi, dạy lại cho AI, tự kiểm tra khi không có AI; ghi prompt và bảng kiểm chứng | 001–009 | https://aistudio.google.com/docs/prompting-strategies; https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ gọi mô hình, có hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `call-model-api` — Gọi API mô hình | Gọi API bằng SDK, giữ kín khóa API, quản lý lịch sử hội thoại | python/core#025 | https://platform.claude.com/docs/en/build-with-claude/working-with-messages |
| 014 | `streaming-and-errors` — Stream và xử lý lỗi | Nhận câu trả lời dạng stream; xử lý lỗi, timeout và giới hạn tốc độ bằng retry có giới hạn | 013 | https://platform.claude.com/docs/en/build-with-claude/streaming; https://platform.claude.com/docs/en/api/errors |
| 015 | `tokens-and-cost` — Token, chi phí và context window | Đếm token, so số token tiếng Việt và tiếng Anh, ước lượng chi phí, cắt lịch sử khi quá dài (đi sâu hơn #003) | 013 | https://platform.claude.com/docs/en/build-with-claude/token-counting; https://platform.claude.com/docs/en/build-with-claude/context-windows |
| 016 | `prompting-in-code` — Prompt trong code | Viết system prompt, few-shot, mẫu prompt có biến và thẻ; lưu prompt có phiên bản (đi sâu hơn #007) | 013 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices |
| 017 | `structured-output` — Đầu ra có cấu trúc | Nhận JSON theo schema, kiểm tra bằng code, xử lý khi sai | 016 | https://platform.claude.com/docs/en/build-with-claude/structured-outputs |
| 018 | `choosing-a-model` — Chọn mô hình | Đọc model card; so mô hình đóng và mở, nhanh và suy luận theo chất lượng, giá, độ trễ | 015 | https://platform.claude.com/docs/en/about-claude/models/choosing-a-model; https://huggingface.co/docs/hub/model-cards |
| 019 | `ollama-local` — Chạy mô hình cục bộ bằng Ollama | Tải và gọi một mô hình mở trên máy mình; nêu giới hạn phần cứng | 013, 018 | https://docs.ollama.com/ |
| 020 | `first-eval` — Bộ đánh giá đầu tiên | Viết 20 ca kiểm tra có tiêu chí rõ, chấm bằng code, so hai prompt bằng số | 016, 017 | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests |
| 021 | `mini-project-chatbot` — Mini-project: chatbot đơn giản | Chatbot dòng lệnh có stream, giới hạn chi phí và bộ đánh giá | 013–020 | https://platform.claude.com/docs/en/build-with-claude/working-with-messages |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng RAG hoặc agent.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 022 | `embeddings` — Embedding | Biến câu thành vector, đo độ giống, so hai mô hình embedding trên tiếng Việt | 021 | https://sbert.net/; https://platform.claude.com/docs/en/build-with-claude/embeddings |
| 023 | `semantic-search` — Tìm kiếm ngữ nghĩa | Lưu và tìm vector bằng pgvector; so với tìm theo từ khóa | 022, database/core#024 | https://github.com/pgvector/pgvector |
| 024 | `chunking` — Chia tài liệu | Chia tài liệu theo cấu trúc, chọn kích thước đoạn bằng số đo | 023 | https://www.anthropic.com/engineering/contextual-retrieval |
| 025 | `rag-citations` — RAG có trích dẫn | Tìm, đưa vào prompt, trả lời kèm nguồn; nói "không đủ thông tin" khi thiếu | 017, 024 | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations |
| 026 | `hybrid-search-rerank` — Hybrid search và rerank | Kết hợp từ khóa với vector, xếp lại kết quả, đo chất lượng bước tìm | 025 | https://www.anthropic.com/engineering/contextual-retrieval; https://sbert.net/examples/cross_encoder/applications/README.html |
| 027 | `mini-project-rag-doc` — Mini-project: hỏi đáp trên tài liệu | Hỏi đáp trên tài liệu của mình, có trích dẫn và bộ đánh giá | 022–026 | https://github.com/pgvector/pgvector |
| 028 | `tool-calling` — Gọi công cụ | Khai báo công cụ, chạy hàm, trả kết quả và lỗi về mô hình | 017 | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| 029 | `agent-loop` — Vòng lặp agent | Tự viết vòng lặp agent có giới hạn bước; phân biệt workflow và agent | 028 | https://www.anthropic.com/engineering/building-effective-agents |
| 030 | `mcp` — Model Context Protocol | Giải thích host, client, server; viết một MCP server nhỏ và nối vào ứng dụng; ghi rõ phiên bản đặc tả MCP đang dùng (hiện là 2026-07-28) | 028 | https://modelcontextprotocol.io/docs/getting-started/intro; https://modelcontextprotocol.io/docs/develop/build-server; https://modelcontextprotocol.io/specification/2026-07-28/changelog |
| 031 | `coding-agents-and-skills` — Coding agent và skill | Dùng coding agent trên một repo thật: viết file hướng dẫn, viết một skill, xem lại diff và chạy test trước khi nhận | 029, 030, git/core#013 | https://code.claude.com/docs/en/overview; https://code.claude.com/docs/en/skills; https://agentskills.io/home |
| 032 | `automated-evals` — Đánh giá tự động | Dùng LLM chấm điểm và đối chiếu với người chấm; chạy lại bộ đánh giá mỗi khi đổi prompt | 020, 027 | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests |
| 033 | `mini-project-agent` — Mini-project: agent có công cụ | Agent dùng hai công cụ và một MCP server, có test và giới hạn chi phí | 028–032 | https://www.anthropic.com/engineering/building-effective-agents |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống LLM chạy thật và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 034 | `context-engineering` — Context engineering | Chọn, nén, tách và lưu context cho tác vụ dài; thêm bộ nhớ ngoài | 029 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; https://platform.claude.com/docs/en/build-with-claude/context-editing |
| 035 | `agent-patterns` — Mẫu thiết kế agent | So sánh chaining, routing, song song, orchestrator và nhiều agent; chọn mẫu đơn giản nhất đủ dùng | 034 | https://www.anthropic.com/engineering/building-effective-agents |
| 036 | `agent-evals` — Đánh giá agent | Đánh giá kết quả và cả đường đi của agent; phân loại lỗi từ log thật | 032, 035 | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents |
| 037 | `llm-security` — An toàn và prompt injection | Chặn prompt injection gián tiếp, cấp quyền tối thiểu, sandbox, xin người duyệt thao tác nguy hiểm | 030, 035 | https://genai.owasp.org/llm-top-10/; https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks |
| 038 | `llm-observability` — Giám sát hệ thống LLM | Ghi trace từng bước, theo dõi chất lượng, chi phí, độ trễ mà không lộ dữ liệu cá nhân | 033 | https://opentelemetry.io/docs/specs/semconv/gen-ai/ |
| 039 | `cost-latency-caching` — Chi phí, độ trễ, cache và batch | Dùng prompt caching, batch, chọn mô hình theo việc; chứng minh tiết kiệm bằng số | 015, 038 | https://platform.claude.com/docs/en/build-with-claude/prompt-caching; https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| 040 | `multimodal-input` — Ảnh và tài liệu | Đọc ảnh, hóa đơn, PDF bằng mô hình đa phương thức và kiểm tra kết quả | 017 | https://platform.claude.com/docs/en/build-with-claude/vision |
| 041 | `finetuning-lora` — Fine-tuning bằng LoRA | Quyết định khi nào fine-tune thay vì prompt hoặc RAG; chạy LoRA trên mô hình nhỏ (cần GPU thuê) | 027, 032 | https://huggingface.co/docs/peft/index; https://arxiv.org/abs/2106.09685 |
| 042 | `quantization-serving` — Lượng hóa và phục vụ mô hình | Giảm kích thước mô hình, phục vụ nhiều người dùng, đo đánh đổi chất lượng | 019, 041 | https://huggingface.co/docs/transformers/quantization/overview; https://docs.vllm.ai/en/latest/ |
| 043 | `mini-project-production` — Mini-project: trợ lý chạy thật | Triển khai một trợ lý có API, giám sát, đánh giá, giới hạn quyền và chi phí | 034–039, python/fastapi#025 | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 044 | `transformer-from-scratch` — Transformer và attention từ đầu | Viết self-attention và một khối transformer bằng PyTorch | 022 | https://github.com/rasbt/LLMs-from-scratch |
| 045 | `training-loop` — Vòng lặp huấn luyện | Viết loss, optimizer, đánh giá và lưu checkpoint bằng PyTorch | 044 | https://docs.pytorch.org/tutorials/beginner/introyt/trainingyt.html |
| 046 | `train-small-model` — Huấn luyện mô hình nhỏ | Huấn luyện một mô hình ngôn ngữ nhỏ và đọc đường loss | 045 | https://github.com/rasbt/LLMs-from-scratch |
| 047 | `rlhf-and-dpo` — RLHF và DPO | Giải thích học từ sở thích con người; so sánh RLHF với DPO | 041, 046 | https://rlhfbook.com/; https://arxiv.org/abs/2305.18290 |
| 048 | `reasoning-models` — Mô hình suy luận | Giải thích học tăng cường tạo ra khả năng suy luận thế nào; nêu cái giá về token và độ trễ | 047 | https://arxiv.org/abs/2501.12948; https://huggingface.co/learn/llm-course/chapter12/1 |
| 049 | `inference-optimization` — Tối ưu suy luận | Giải thích KV cache, batching liên tục và vì sao context dài tốn kém | 042, 044 | https://huggingface.co/docs/transformers/kv_cache; https://docs.vllm.ai/en/latest/ |
| 050 | `llm-architecture-tradeoffs` — Trade-off kiến trúc | Chọn giữa prompt, RAG, agent, fine-tuning, tự host cho ba bài toán thật bằng số đo | 039, 041, 049 | https://www.anthropic.com/engineering/building-effective-agents |
| 051 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích transformer, RAG hoặc agent cho người mới | 044, 050 | — |

## Đối chiếu từ bản 39 bài (trước 2026-12-22)

| Bản cũ | Bản mới | Ghi chú |
|---|---|---|
| 001–003 | 001–003 | Giữ số |
| 004 `ai-fluency-4d`, 005 `description-and-prompting` | 005, 007 | Đổi số; phần Delegation tách thành 006 |
| 006 `discernment-and-diligence` | 008, 009 | Tách đôi |
| 007 `project-ai-study-buddy` | 012 | Đổi số |
| 008 `tokens-and-embeddings`, 009 `tokenizer-practice`, 014 `context-window` | 015, 022 | Gộp theo token và embedding |
| 010 `call-model-api`, 011 `prompting`, 012 `simple-eval`, 013 `ollama-local` | 013, 016, 020, 019 | Đổi số |
| 015 `model-cards`, 036 `llm-tradeoffs` | 018, 050 | Mở rộng |
| 016 `mini-project-simple-chatbot` | 021 | Đổi số |
| 017 `text-splitting`, 018 `vector-search`, 019 `rag-citations`, 022 `semantic-search` | 024, 023, 025, 023 | Dùng pgvector thay Pinecone |
| 020 `tool-calling`, 031 `agent-basics`, 032 `mini-project-agent` | 028, 029, 033 | Agent từ L3 xuống L2 |
| 021 `embedding-comparison` | 022 | Gộp |
| 023 `eval-with-test`, 024 `mini-project-rag-doc` | 032, 027 | Đổi số |
| 025 `basic-finetuning`, 029 `quantization` | 041, 042 | Đổi số |
| 026 `cost-latency-caching`, 030 `batch-inference` | 039 | Gộp |
| 027 `safety-and-prompt-injection` | 037 | Đổi số |
| 028 `structured-output` | 017 | Từ L3 xuống L1 |
| 033 `transformer-from-scratch`, 034 `train-small-model`, 035 `pytorch-training` | 044, 046, 045 | Dạy vòng lặp huấn luyện trước khi huấn luyện mô hình |
| 037 `rlhf-basics` | 047 | Thêm DPO |
| 038 `model-merging` | (bỏ) | Ít dùng với người học ứng dụng |
| 039 `capstone-teaching` | 051 | Đổi số |

Bài mới: `choosing-ai-tools` (004), `hybrid-search-rerank` (026), `mcp` (030), `context-engineering` (034), `agent-patterns` (035), `agent-evals` (036), `llm-observability` (038), `multimodal-input` (040), `mini-project-production` (043), `reasoning-models` (048), `inference-optimization` (049). Căn cứ: danh sách chủ đề AI Engineer và AI Agents của roadmap.sh (https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/ai-engineer/content), khóa Stanford CS329Z (https://www.youtube.com/watch?v=Vr1NzH8bT44) và khóa AI Engineering của Dave Ebbelaar (https://www.youtube.com/watch?v=XzjSx7u9mGw), xem ngày 2026-12-22.

Cập nhật 2026-12-22 (rà cho người mới): L0 gom khung 4D vào một bài mở miễn phí `ai-fluency-4d` (#005), các bài khác không dùng tài liệu AI Fluency; đổi tên bốn bài `#006–009`; thêm `what-is-ai-agent` (010), `what-is-mcp` (011), `coding-agents-and-skills` (031); tách `streaming-and-errors` (014) khỏi `call-model-api`.
