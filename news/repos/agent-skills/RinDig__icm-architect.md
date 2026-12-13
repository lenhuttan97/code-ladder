# RinDig/icm-architect

- Link: https://github.com/RinDig/icm-architect
- Nhóm: agent-skills · Ngôn ngữ: Python · License: MIT
- Sao: 11,872 lúc 2026-12-13 · Release / commit mới nhất: không có release; commit cuối 2026-10-24
- Đọc ngày: 2026-12-13

## Là gì

`icm-architect` là một skill dạng `SKILL.md` thiết kế một quy trình, ý tưởng hoặc mớ kiến thức thành "ICM workspace", hoặc chuyển một thư mục/repo/vault có sẵn sang dạng đó. ICM (Interpretable Context Methodology) thay code orchestration bằng cấu trúc thư mục: thư mục đánh số mang thứ tự, phân cấp mang phạm vi context, file markdown mang trạng thái.

Ý chính trong SKILL.md: một agent, đọc đúng file vào đúng lúc, làm được việc của một multi-agent framework — và người mở thư mục bất kỳ là thấy ngay hệ đang ở trạng thái nào, vì trạng thái là file.

Phương pháp lấy từ bài báo "Interpretable Context Methodology: Folder Structure as Agent Architecture" (Van Clief & McDermott, arXiv:2603.16021, MIT).

## Vấn đề nó giải quyết

Multi-agent framework phải viết code điều phối, log, state store; người ngoài không nhìn thấy hệ đang chạy tới đâu. Cách cũ: hoặc dồn tất cả vào một prompt dài (phình context), hoặc dựng framework (LangGraph, CrewAI…) cho một việc mà thực ra chỉ là "làm bước 1, kiểm tra, làm bước 2". ICM nói rằng thứ tự và phạm vi context đã có sẵn trong cách người ta mô tả công việc — chỉ cần chép nó ra thành thư mục.

## Cách hoạt động

Ba primitive:
- **Sequence**: thư mục đánh số `01_`, `02_`…; `output/` của bước trước là input của bước sau.
- **Shelf**: một thư mục chứa các file cùng hình dạng, mỗi file copy từ một template trong `_templates/`.
- **Catalog**: file nhỏ chỉ trỏ xuống, không chứa nội dung: `AGENTS.md`, `CONTEXT.md`, index sinh tự động.

Hai mode:
- **Build**: phỏng vấn để lấy cấu trúc đã có trong cách người dùng kể công việc (đơn vị lặp lại là gì, một lượt chạy gồm gì, chỗ nào dừng để kiểm, cái gì cố định, cái gì mới mỗi lần, "done" là file nào), rồi chọn form và dựng workspace nhỏ nhất đủ chứa cấu trúc đó.
- **Restructure**: audit thư mục có sẵn, phân loại từng file (catalog / contract / factory / product / dead), tìm cái gì trỏ tới nó, đưa ra migration map để duyệt, rồi migrate và validate.

Các form là công thức trên ba primitive: Pipeline, Record library, Knowledge bundle, Context map, System map; lồng nhau được. Mỗi bước kết thúc bằng một **check** (người, script, hoặc model nhỏ) và ghi `check.md` với dòng đầu `pass` hoặc `fail: <why>`. Mỗi kết quả được kiểm bằng **walk test**: một agent không có memory phải tự định hướng, làm việc và báo trạng thái chỉ từ file.

File/thư mục nguồn: `SKILL.md` (method, 10 invariant), `references/core.md`, `references/forms.md`, `references/bundle-from-sources.md`, `references/system-map.md`, `assets/templates/*` (stage-CONTEXT, plan, process, claim, source…), `scripts/` (index.py, links.py, quotes.py, viz.py — Python 3 stdlib).

Sơ đồ động gợi ý: `AGENTS.md` ở gốc như bảng chỉ đường → rẽ vào `02_…/CONTEXT.md` (đọc gì, làm gì, ghi gì, check gì) → chạm `check.md` (pass/fail), fail thì dừng tại chỗ, không lan sang bước sau.

## Cài đặt và dùng thử

Không có lệnh cài: copy nguyên thư mục `icm-architect/` (tên phải khớp) vào chỗ agent đọc skill. Bảng trong README: Codex `~/.agents/skills/`, Gemini CLI `~/.gemini/skills/`, Hermes Agent `~/.hermes/skills/`, Claude Code `~/.claude/skills/` hoặc `.claude/skills/`, Claude apps thì zip thư mục và upload ở Customize → Skills, Cursor/Copilot thì thư mục skill của client đó.

Sau đó nói: "ICM this", "structure this for agents", "build me a workspace for X".

Yêu cầu: chỉ cần agent đọc được file; `scripts/` là Python 3 stdlib, không bắt buộc (agent không có shell thì bỏ qua). Không cần GPU: chạy tốt trên CPU 16 nhân/30 GB RAM.

## Ví dụ cụ thể

README nêu ba form hay dùng: **Knowledge bundle** dựng từ transcript và tài liệu nghiên cứu, "mỗi câu trích dẫn được kiểm lại với nguồn" (script `quotes.py`); **Pipeline** cho một quy trình lặp có bước kiểm; **System map** để hỏi "một thay đổi sẽ chạm cái gì". Một ví dụ dùng thật (input/output cụ thể) không có trong README — (chưa xác minh).

## So sánh

| | icm-architect | superpowers (obra) | Multi-agent framework (LangGraph, CrewAI) |
|---|---|---|---|
| Orchestration | Cấu trúc thư mục + file markdown | Skill điều phối trong phiên agent | Code (graph, node, state) |
| Trạng thái | File trên đĩa, người đọc được | Trong phiên agent | State object / DB |
| Người ngoài nhìn thấy tiến độ | Có (mở thư mục) | Không | Qua log/UI phải làm thêm |
| Phụ thuộc | Không (markdown + Python stdlib) | Harness của từng agent | Thư viện runtime |

Dùng icm-architect khi: công việc lặp theo bước rõ ràng, nhiều người/agent cùng đọc, muốn thấy trạng thái bằng mắt và không muốn thêm runtime. Dùng framework khi: cần chạy song song phức tạp, retry, streaming, tích hợp hạ tầng. Dùng superpowers khi cần quy trình phát triển phần mềm (spec → plan → TDD) chứ không phải cấu trúc tri thức.

## Hạn chế và rủi ro

- MIT, nhưng repo nhỏ và mức bảo trì thấp: commit cuối 2026-10-24, không có release (theo GitHub API ngày 2026-12-13).
- Không có test/CI công khai cho `scripts/` (chưa xác minh).
- Chi phí thật: phải dựng và duy trì cấu trúc; workspace sai cấu trúc còn tệ hơn một prompt dài. README tự đặt giới hạn ~8.000 token mỗi bước, phải tự kiểm.
- Rủi ro "check" do model nhỏ đảm nhận: check sai thì lỗi lan tiếp — README thừa nhận check là điểm dừng, nhưng chất lượng check phụ thuộc người cấu hình.
- Method dựa trên một bài báo arXiv; chưa có benchmark độc lập cho việc "một agent thay multi-agent framework" (chưa xác minh).

## Dùng được cho code-ladder?

Có, rất hợp: repo này đã theo đúng tinh thần ICM (`lesson.md` là nguồn duy nhất, `video/` dẫn xuất, `docs/`, `templates/`, `news/`). Skill này là cách kiểm lại cấu trúc: mỗi thư mục một việc, `AGENTS.md` ngắn và chỉ trỏ đường, mỗi bước có check. Cũng dùng được để dạy track `llm` phần "context engineering" không cần framework.

## Ý tưởng video

- Loại: tech · Level: L3 · Track: llm · Độ dài ước tính: 10 phút
- Tiêu đề: "Thay multi-agent framework bằng… thư mục: ICM hoạt động thế nào?"
- Dàn ý:
  1. Mồi: một repo bài học có 200 file, agent mở đúng file nào để làm video tiếp theo?
  2. Hứa: xem xong bạn dựng được workspace mà agent tự định hướng và người đọc được trạng thái.
  3. Giải thích + sơ đồ động: ba primitive (sequence, shelf, catalog) hiện dần.
  4. Sơ đồ động: `AGENTS.md` → `CONTEXT.md` → `output/` → `check.md` pass/fail, fail chặn tại chỗ.
  5. So sánh: ICM và LangGraph/CrewAI — file trên đĩa so với state trong code.
  6. Code/demo: cây thư mục thật của code-ladder đặt cạnh cấu trúc ICM (không chạy repo).
  7. Lỗi hay gặp: nhồi nội dung vào `AGENTS.md`; bỏ qua check; workspace quá lớn cho một bước.
  8. Chốt: cấu trúc là kiến trúc; bài sau nói về kiểm context.
- Sơ đồ động cần vẽ: catalog trỏ xuống shelf, và điểm check chặn luồng khi fail.

## Nguồn

- https://github.com/RinDig/icm-architect
- https://github.com/RinDig/icm-architect/blob/main/SKILL.md
- https://arxiv.org/abs/2603.16021 (đường dẫn theo README, chưa mở)
