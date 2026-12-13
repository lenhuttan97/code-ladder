# tradermonty/claude-trading-skills

- Link: https://github.com/tradermonty/claude-trading-skills
- Nhóm: agent-skills · Ngôn ngữ: Python · License: MIT
- Sao: 10,830 lúc 2026-12-13 · Release / commit mới nhất: không có release; commit cuối 2026-12-13
- Đọc ngày: 2026-12-13

## Là gì

Bộ skill Claude dành cho nhà đầu tư cá nhân ít thời gian: phân tích thị trường, chart kỹ thuật, lịch kinh tế, screener, quản trị rủi ro, nhật ký giao dịch và rút bài học. Tác giả nói rõ mục tiêu **không phải** để AI quyết định mua/bán, mà để chuẩn hoá quy trình: review thị trường → quản trị rủi ro → lập kế hoạch → ghi nhật ký → cải thiện.

Repo có khoảng 80 skill trong `skills/` (ví dụ `market-breadth-analyzer`, `vcp-screener`, `position-sizer`, `drawdown-circuit-breaker`, `pre-trade-discipline-gate`, `trader-memory-core`, `signal-postmortem`, `kanchi-dividend-review-monitor`), 14 workflow khai báo bằng YAML trong `workflows/`, cùng `agents/`, `commands/`, `workflows/`, `state/`, `examples/`, `audits/`, `skill-packages/`.

Điểm đáng học về mặt thiết kế: đây là ví dụ "skill + workflow manifest" — skill nhỏ, còn thứ tự và cổng quyết định nằm trong file YAML đọc được.

## Vấn đề nó giải quyết

Nhà đầu tư cá nhân bận rộn hay bỏ bước: xem thị trường qua cảm tính, mua trước khi xác định rủi ro, không ghi lại vì sao vào lệnh nên không học được gì. Các nền tảng tín hiệu thì bán "mua mã này", không dạy quy trình. Repo này đóng gói quy trình của tác giả thành skill có cổng: ví dụ muốn tìm cơ hội swing phải qua `drawdown-circuit-breaker` và `pre-trade-discipline-gate` trước.

## Cách hoạt động

Ba tầng:
- **Skill** (`skills/<name>/SKILL.md`): mỗi skill làm một việc, có input rõ, nhiều skill dạng "analyzer / screener / gate / coach".
- **Workflow** (`workflows/*.yaml`): manifest "machine-readable" nêu đúng skill nào, cổng quyết định nào, artifact nào, theo thứ tự. Ví dụ `market-regime-daily.yaml` (15 phút kiểm thị trường mỗi ngày), `core-portfolio-weekly.yaml` (review tuần, cần Alpaca hoặc CSV tay), `swing-opportunity-daily.yaml` (chỉ tìm cơ hội khi rủi ro cho phép).
- **Lệnh/agent + state**: `commands/`, `agents/`, `state/` (trạng thái cục bộ giữa các lần chạy), `lifecycle` qua `launchd/` cho macOS.

Dữ liệu: mặc định chạy được không cần API trả phí; tuỳ chọn FMP, FINVIZ Elite, Alpaca (broker/data). Có `data-quality-checker` để chặn khi thiếu dữ liệu — ví dụ preview trong docs cho thấy posture "REDUCE_ONLY, exposure ceiling 36%, confidence LOW vì thiếu input".

Sơ đồ động gợi ý: một phễu — dữ liệu thị trường → chỉ báo regime/breadth → cổng rủi ro (`drawdown-circuit-breaker`) → screener → `pre-trade-discipline-gate` → kế hoạch lệnh → `trader-memory-core` (ghi nhật ký) → `signal-postmortem` (bài học). Vẽ rõ cổng nào có thể chặn toàn bộ phễu.

## Cài đặt và dùng thử

README dẫn đường: cài như plugin Claude Code (thư mục `.claude-plugin/`), rồi đi theo "Your First Week" (`docs/en/your-first-week.md`) từ cài đặt → một lần kiểm thị trường không cần API trả phí → mục nhật ký đầu tiên → review tuần đầu. Có "Offline Quick Start" chạy bằng dữ liệu giả định.

Lệnh cài cụ thể không có trong phần README tôi đọc — (chưa xác minh); cần xem `docs` để lấy lệnh chính xác.

Yêu cầu: Claude (Skills có trên Free/Pro/Max/Team/Enterprise theo README, nhưng Claude Code có điều kiện tài khoản riêng); không cần GPU. Máy CPU 16 nhân/30 GB RAM: chạy tốt, vì skill chủ yếu đọc dữ liệu và tính chỉ báo.

## Ví dụ cụ thể

README có preview (dùng dữ liệu hư cấu): một **Market Posture Summary** với "exposure ceiling 36%", trạng thái `REDUCE_ONLY`, confidence `LOW` vì thiếu input nghiêm trọng — tức hệ thống từ chối đưa ra khuyến nghị khi dữ liệu không đủ. Một **Weekly Performance Digest** cho bốn lệnh đã đóng: win rate 50%, lợi nhuận thực hiện 75 USD. Đây là hình minh hoạ trong repo, không phải kết quả chạy trên máy tôi (chưa xác minh).

## So sánh

| | claude-trading-skills | last30days-skill | Nền tảng tín hiệu / bot giao dịch |
|---|---|---|---|
| Mục tiêu | Quy trình quyết định cho người | Nghiên cứu chủ đề đa nguồn | Ra tín hiệu / vào lệnh tự động |
| Có cổng rủi ro | Có (gate skill + workflow YAML) | Không | Thường không |
| Yêu cầu dữ liệu | Không bắt buộc API trả phí | Key tuỳ nguồn | Gói dữ liệu |
| Trách nhiệm | Người dùng | Người dùng | Nhà cung cấp tín hiệu |

Dùng repo này khi: bạn muốn kỷ luật quy trình và ghi nhật ký. Dùng nền tảng tín hiệu khi: chỉ cần danh sách mã. Dùng last30days khi: cần bối cảnh tin tức/cộng đồng quanh một mã.

## Hạn chế và rủi ro

- MIT; README tự nêu disclaimer: chỉ cho học tập/nghiên cứu, **không** phải lời khuyên đầu tư, không phải dịch vụ tín hiệu, không phải nền tảng thực thi; mọi quyết định và thuế/pháp lý là của người dùng.
- Rủi ro tài chính là rủi ro thật: skill có thể sinh kế hoạch lệnh, người dùng vẫn phải tự kiểm.
- Không có release/tag; commit hằng ngày — khó pin phiên bản.
- API tuỳ chọn (FMP, FINVIZ Elite, Alpaca) tốn tiền; đường "manual CSV" là bản suy giảm (README tự nói "degraded fallback").
- Repo rộng (khoảng 80 skill): khó đọc hết; người mới cần theo Navigator / workflow có sẵn.
- README không có benchmark hiệu quả đầu tư — và đúng ra không nên kỳ vọng (chưa xác minh).

## Dùng được cho code-ladder?

Có, chủ yếu làm **mẫu thiết kế** cho track `llm`: cách tách skill nhỏ + workflow YAML + gate + state là thứ dùng lại được cho mọi miền (không chỉ trading). Không dùng cho bài học lập trình thuần; nếu làm nội dung tài chính thì phải giữ disclaimer rõ.

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 9 phút
- Tiêu đề: "Đưa quy trình đầu tư vào agent: skill nhỏ, cổng rủi ro, nhật ký tự động"
- Dàn ý:
  1. Mồi: một tín hiệu "mua đi" không nói bạn nên giữ bao lâu, mất bao nhiêu thì cắt.
  2. Hứa: xem xong bạn biết cách biến quy trình cá nhân thành workflow máy đọc được.
  3. Giải thích + sơ đồ động: phễu regime → cổng rủi ro → screener → gate kỷ luật → nhật ký → postmortem.
  4. Sơ đồ động: cổng rủi ro đóng lại (đỏ) khi thiếu dữ liệu, cả phễu dừng — minh hoạ posture REDUCE_ONLY.
  5. Code/demo: mở `workflows/swing-opportunity-daily.yaml` và một `SKILL.md` (nội dung repo, chưa chạy thử).
  6. So sánh: skill+workflow của repo vs một nền tảng tín hiệu; vs Ponytail/superpowers ở tầng quy trình.
  7. Lỗi hay gặp: bỏ gate vì "thấy chắc"; tin preview hư cấu là kết quả thật; quên disclaimer.
  8. Chốt: giá trị ở quy trình, không ở dự đoán.
- Sơ đồ động cần vẽ: phễu 6 bước với 2 cổng chặn và dòng "dữ liệu thiếu → dừng".

## Nguồn

- https://github.com/tradermonty/claude-trading-skills
- https://github.com/tradermonty/claude-trading-skills/tree/main/skills và /workflows (đọc qua GitHub API)
- https://tradermonty.github.io/claude-trading-skills/ (đường dẫn theo README, chưa mở)
