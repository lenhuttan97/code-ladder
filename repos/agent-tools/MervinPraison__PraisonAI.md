# MervinPraison/PraisonAI

- Link: https://github.com/MervinPraison/PraisonAI
- Nhóm: agent-tools · Ngôn ngữ: Python (có SDK JavaScript/TypeScript) · License: MIT
- Sao: 10,188 lúc 2026-12-13 · Release / commit mới nhất: v4.9.0 (2026-12-12)
- Đọc ngày: 2026-12-13

## Là gì

PraisonAI là framework agent chạy trên máy mình, kể cả hoàn toàn offline. Nó không phải một thư viện lẻ mà một họ package: `praisonaiagents` (lõi: agent, team, workflow, memory, tool), `praisonai` (CLI + dashboard + tích hợp), `praisonai-bot` (gateway 10 kênh chat), `praisonai-code` (agent sửa code trong terminal), `praisonai-mcp` (đưa agent ra cho Cursor/Claude Desktop dùng), `praisonai-train` (fine-tune model mở).

README tự mô tả theo **Five-Layer Agent Stack**: Prompt → Context → Harness → Loop → Graph, bọc ngoài là "Managed Agents" (agent chạy trong sandbox cloud). Mỗi tầng trả lời một câu hỏi riêng, và khi agent làm sai thì tầng chỉ ra chỗ cần sửa — đây là cách tổ chức tài liệu đáng học.

Quy mô: hơn 2 triệu lượt tải PyPI, khoảng 600 release trong một năm, 80+ contributor.

## Vấn đề nó giải quyết

Framework agent thường chỉ cho một hai tầng (prompt + tool) rồi để người dùng tự lo memory, guardrail, dừng vòng lặp, phối hợp nhiều agent. Hệ quả: agent chạy vô hạn, tốn tiền, không ai biết vì sao nó trả lời sai. PraisonAI gom đủ năm tầng vào một API, đồng thời giữ khả năng chạy offline với Ollama để dữ liệu không ra ngoài máy — hướng tới nhóm ngân hàng/bảo hiểm/bệnh viện không được gửi dữ liệu khách hàng ra ngoài.

## Cách hoạt động

Năm tầng, theo bảng trong README:

1. **Prompt** — `instructions=`, `role`/`goal`/`backstory`, `output=`, `templates=`.
2. **Context** — bốn thao tác: ghi (`memory={"user_id": ...}`), chọn (`knowledge=["docs/"]`), nén (`context="summarize"`), cô lập (`handoffs=[specialist]` — sub-agent chỉ nhận vài message cuối và giao các tool, không nhận cả transcript).
3. **Harness** — `tools=`, `MCP(...)`, `guardrails=`, `approval=True` (cổng người duyệt trước tool nguy hiểm), `hooks=`, `sandbox=`.
4. **Loop** — `ExecutionConfig(max_iter=30, max_budget=0.50, on_budget_exceeded="stop")`, `autonomy=True` cho `run_autonomous()`; kết quả có `completion_reason` ∈ `goal | no_tool_calls | max_iterations | timeout | doom_loop | needs_help | error`. Phát hiện doom loop bật mặc định: lặp tool y hệt, hoặc dao động A→B→A→B; poller có output đổi thì không bị chặn.
5. **Graph** — `AgentFlow` với 7 cách chạy bước: tuần tự, `route()` (chọn nhánh), `parallel()` (fan-out, tự join), `loop()`, `repeat()` (evaluator–optimizer), `when`/`If`, `include`; và `handoffs`. Cùng graph viết được bằng YAML, không cần Python.

Ngoài ra: `AgentTeam` chạy cùng danh sách task theo ba kiểu (sequential, hierarchical có manager, workflow); gateway bot 10 kênh (Telegram, Discord, Slack, WhatsApp, Signal, Email, AgentMail, Linear, Webhook, Local) với pairing, rate limit, một session mỗi chat; MCP hai chiều — agent dùng MCP server (stdio/SSE/Streamable HTTP/WebSocket) và `praisonai-mcp` phục vụ 85 tool cho 22 client (Cursor, Claude Desktop, Claude Code, VS Code, Codex…). "PraisonAI Ship (OpenShip)" làm draft PR từ feature branch (secret guard, self-review, PR steward sửa CI tối đa 3 lần, người vẫn merge).

Sơ đồ động gợi ý: năm vòng tròn lồng nhau; chạy một task thì chấm sáng từ trong ra — prompt → context được chọn → tool call có approval → vòng lặp có budget → graph quyết định ai chạy tiếp. Nhánh phụ vẽ `tools_run_on="docker"` (một sandbox dùng chung cho cả workflow) so với `run_on="anthropic"` (cả agent chạy ngoài).

## Cài đặt và dùng thử

(**chưa chạy thử**)

```bash
pip install praisonai
export OPENAI_API_KEY="your-api-key"
```

```python
from praisonai import Agent

agent = Agent(instructions="You are a helpful assistant.")
print(agent.start("In two sentences, why do some companies keep their data on their own computers?"))
```

Chỉ cần lõi: `pip install praisonaiagents` rồi `from praisonaiagents import Agent`.

Offline với Ollama: `pip install praisonai` (hoặc `pip install "praisonaiagents[llm]"`), `ollama pull llama3.2`, dùng model `ollama/llama3.2`, không cần API key.

Muốn đầy đủ CLI + bot + dashboard: `pip install "praisonai[dashboard]"` rồi `praisonai setup`; có cả desktop app cho macOS/Windows/Linux.

Yêu cầu máy: không GPU nếu gọi model qua API hoặc Ollama chạy CPU model nhỏ; máy CPU 16 nhân/30 GB RAM chạy được Llama 3.2 3B ở mức chấp nhận. Fine-tune (`praisonai-train`) mới cần GPU.

## Ví dụ cụ thể

README có sẵn đoạn chạy thật minh hoạ: một `deploy(env)` tool, `approval=True`, agent "Deploy to staging, then list the files you can read" — tức minh hoạ cổng duyệt chặn tool nguy hiểm. Ví dụ `run_autonomous` in ra `completion_reason`. Ví dụ AgentFlow với `route`/`parallel`/`repeat` cho ticket "login fails on Safari". Output thực tế của các lần chạy này không in trong README (chưa xác minh).

## So sánh

| | PraisonAI | hermes-agent | LangGraph | CrewAI |
|---|---|---|---|---|
| Mục tiêu | Framework 5 tầng + bot/MCP/offline | Agent hoàn chỉnh có gateway | Graph state machine | Crew nhiều agent |
| Chạy offline | Có (Ollama, có train) | Có (model tuỳ chọn) | Có nếu tự nối | Có nếu tự nối |
| Gateway chat | 10 kênh | 25+ adapter | Không | Không |
| Ngôn ngữ | Python + JS/TS SDK | Python | Python/JS | Python |
| Mô hình tổ chức | Five-Layer Stack | Agent loop + memory | Node/edge | Crew/task |

Dùng PraisonAI khi: cần một framework đầy đủ, muốn chạy local, cần graph nhiều bước và gateway chat trong cùng một hệ. Dùng hermes-agent khi: cần agent tự chủ 24/7 có memory tự sinh. Dùng LangGraph khi: muốn kiểm soát state machine ở mức thấp.

## Hạn chế và rủi ro

- MIT, nhưng nhịp release rất nhanh (~600 release/năm): API có thể đổi; phải pin version.
- README quảng cáo nhiều sản phẩm đang "early access" (Private AI, handover, OpenShip) — phần đã chạy ổn chỉ là framework; phần enterprise là tiếp thị (chưa xác minh mức hoàn thiện).
- Repo rất rộng (agents, bot, code, mcp, train, dashboard, JS SDK): chi phí học cao, dễ chọn nhầm package.
- Agent có `approval`, `guardrails`, `sandbox` — nhưng mặc định vẫn là code chạy bằng user của bạn nếu bạn không bật sandbox; README nói `tools_run_on="docker"` là tuỳ chọn.
- Telemetry: README nói mặc định không gửi, có biến `DO_NOT_TRACK=true`; vẫn nên kiểm khi dùng nội bộ.
- Có cả desktop app và installer `curl | bash` — cần tin nguồn.
- Không có benchmark độc lập cho chất lượng agent (chưa xác minh).

## Dùng được cho code-ladder?

Có, ở hai mức: (1) làm tài liệu tham chiếu cho track `llm` L2–L4 — cách chia "năm tầng" là khung giải thích rất tốt khi dạy "vì sao agent hỏng"; (2) làm ví dụ so sánh framework (PraisonAI vs LangGraph vs CrewAI) trong một bài học. Không cần cho công việc hằng ngày của repo (đang dùng OpenCode + Claude Code).

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 12 phút
- Tiêu đề: "Agent hỏng vì tầng nào? Năm tầng của PraisonAI"
- Dàn ý:
  1. Mồi: agent lặp một tool 40 lần, đốt 2 USD, không ai biết lỗi ở đâu.
  2. Hứa: xem xong bạn có khung 5 tầng để chẩn đoán agent của mình.
  3. Giải thích + sơ đồ động: năm vòng tròn lồng nhau, mỗi vòng một câu hỏi.
  4. Sơ đồ động: một turn chạy qua 5 tầng — prompt, context được chọn, approval chặn tool, budget dừng vòng, graph rẽ nhánh.
  5. Code/demo: `ExecutionConfig(max_budget=0.50)` + `completion_reason="doom_loop"` (nội dung README, chưa chạy thử).
  6. So sánh: PraisonAI / LangGraph / CrewAI ở mức "ai lo tầng nào".
  7. Lỗi hay gặp: bật tool nguy hiểm mà không `approval`; tưởng `sandbox` mặc định bật; không pin version vì release quá nhanh.
  8. Chốt: agent hỏng luôn là hỏng ở một tầng cụ thể.
- Sơ đồ động cần vẽ: một turn hình xoáy ốc qua 5 tầng, có điểm dừng do budget/doom loop.

## Nguồn

- https://github.com/MervinPraison/PraisonAI
- https://praison.ai/docs/concepts/agentflow (đường dẫn theo README, chưa mở)
- https://praison.ai/docs/features/doom-loop-detection (đường dẫn theo README, chưa mở)
