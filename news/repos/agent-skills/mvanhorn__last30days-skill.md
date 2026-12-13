# mvanhorn/last30days-skill

- Link: https://github.com/mvanhorn/last30days-skill
- Nhóm: agent-skills · Ngôn ngữ: Python · License: MIT
- Sao: 84,026 lúc 2026-12-13 · Release / commit mới nhất: v4.10.0 (2026-12-10), commit cuối 2026-12-13
- Đọc ngày: 2026-12-13

## Là gì

`/last30days` là một agent skill biến phiên chat thành công cụ nghiên cứu: gõ một chủ đề (người, công ty, sản phẩm, "X vs Y"), skill tìm song song trên Reddit, X, YouTube, TikTok, Instagram, Hacker News, Polymarket, GitHub, arXiv, Techmeme, Yahoo Finance, LinkedIn, Bluesky, Threads, Pinterest, Trustpilot… rồi chấm điểm theo lượt tương tác thật và tổng hợp thành một bản brief có trích nguồn.

README tự gọi nó là "agentic social search engine" và nhấn mạnh khác biệt: Google gom nội dung của biên tập viên, còn skill này tìm "những người thật đang bàn gì" trong 30 ngày gần nhất.

Ngoài bản brief, skill còn có chế độ discovery (tìm chủ đề đang lên), `--store` ghi SQLite để theo dõi nhiều lần chạy, watchlist gửi Slack/webhook, briefing ngày/tuần, "library" tạo index HTML + Atom feed và tìm lại các brief cũ.

## Vấn đề nó giải quyết

Trước một cuộc họp, một bài viết hay một quyết định chọn công cụ, người ta phải mở từng tab: Reddit, X, YouTube, HN, mỗi nơi một kiểu tìm, mất khoảng 90 phút (một trích dẫn trong README nói vậy). Không AI nào có quyền truy cập tất cả: ChatGPT có Reddit nhưng không có X/TikTok, Gemini có YouTube nhưng không có Reddit. Skill này giải quyết bằng cách dùng key/session của chính người dùng để cầu nối các nền tảng, rồi để agent chấm điểm và hợp nhất câu chuyện.

## Cách hoạt động

Theo README, luồng bảy bước: (1) bạn gõ chủ đề; (2) agent "resolve" các nguồn liên quan — handle X, repo GitHub, subreddit, hashtag TikTok, channel YouTube; (3) tìm song song nhiều nguồn, mở rộng truy vấn; (4) lấy chiều sâu: transcript YouTube, top comment Reddit kèm upvote, caption TikTok, odds Polymarket; (5) hợp nhất cùng một câu chuyện thành một cluster; (6) tổng hợp thành brief có trích dẫn, xếp theo mức tương tác; (7) phiên chat tiếp tục dùng brief làm nền.

Thành phần trong repo: `skills/last30days/` (SKILL.md + `scripts/last30days.py`, `watchlist.py`, `briefing.py`), `mcp/` (MCP server), `rust/` (phần engine viết Rust — (chưa xác minh chi tiết), `scripts/` (cài đặt, hook), `docs/`, `tests/`, `fixtures/`, `assets/`, `changelog.d/`. Plugin Claude Code đăng ký hook `Stop` qua `.claude-plugin/hooks.json` chạy `scripts/capture_brief_hook.py` để lưu brief sau mỗi lượt.

Chấm điểm: nguồn được xếp theo tương tác thật (upvote, like, view, odds có tiền thật), có bước rerank bằng "reasoning provider" nếu shell có key (`OPENAI_API_KEY`, `XAI_API_KEY`, `OPENROUTER_API_KEY`, `GOOGLE_API_KEY`…); không có key thì chấm local.

Sơ đồ động gợi ý: chủ đề ở giữa → toả ra 20+ nguồn (mỗi nguồn một key/session khác nhau, vẽ bằng màu khác) → các item chảy vào bước "cluster cùng câu chuyện" → bước "score theo tương tác" → một file `brief.md`. Nhánh phụ: `--store` ghi SQLite, `library feed` sinh `index.html` + `feed.xml`.

## Cài đặt và dùng thử

Claude Code (**chưa chạy thử**):

```
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

Agent khác (**chưa chạy thử**):

```
npx skills add mvanhorn/last30days-skill -g
```

Chạy trực tiếp engine (**chưa chạy thử**):

```bash
python3 skills/last30days/scripts/last30days.py "AI coding agents" --emit=json
```

Yêu cầu: Python 3.12+, `yt-dlp` (cho YouTube), Node.js (client Bird vendored cho X), tuỳ chọn ScrapeCreators key cho TikTok/Instagram/Threads/Pinterest/LinkedIn. Không GPU rời: chạy tốt trên CPU 16 nhân/30 GB RAM — nặng nhất là gọi API mạng; riêng rerank gửi snippet lên provider nếu có key.

## Ví dụ cụ thể

README có ví dụ in ra: `/last30days Peter Steinberger` → bản brief nói người này vừa vào OpenAI làm Codex, đang tranh cãi với lệnh cấm agent bên thứ ba của Anthropic, 23 PR với tỉ lệ merge 85%, xây "LobsterOS", và một thread r/ClaudeCode 569 upvote. Một ví dụ khác: `/last30days Apple` — tín hiệu từ trang tuyển dụng (vai trò director về thanh toán qua partner API) và từ patent mới, kèm dòng Polymarket 91%. Đây là nội dung README tự công bố, không phải log chạy trên máy tôi (chưa xác minh).

## So sánh

| | last30days | Tự search từng nền tảng | Perplexity / web search |
|---|---|---|---|
| Phạm vi | 20+ nền tảng, có comment/transcript | Từng nơi một | Chủ yếu web công khai |
| Xếp hạng | Theo tương tác thật (upvote, view, odds) | Theo thuật toán của nền tảng | Theo index của máy tìm |
| Chi phí | Nhiều nguồn free, một số cần key trả tiền | Free nhưng tốn thời gian | Gói trả phí |
| Dữ liệu ở đâu | Máy bạn (mặc định), trừ API bạn gọi | Trình duyệt | Cloud |

Dùng last30days khi: cần bức tranh 30 ngày về một người/công ty/chủ đề, có trích dẫn và số liệu tương tác. Dùng web search khi: cần tài liệu chính thức, không cần ý kiến cộng đồng. Dùng tự search khi: chỉ một nền tảng và cần kiểm soát từng bước.

## Hạn chế và rủi ro

- MIT, bảo trì rất tích cực (release v4.10.0 ngày 2026-12-10).
- Rủi ro dữ liệu: mặc định chạy local nhưng **rerank gửi chủ đề + snippet lên provider** nếu shell có key (README nói rõ, kể cả key bạn đặt cho tool khác). Muốn local: xem `CONFIGURATION.md` mục reasoning provider priority.
- Nhiều nguồn phụ thuộc key trả tiền hoặc session trình duyệt; kết quả khác nhau tuỳ key (README nói "availability depends on credentials, installed tools, the topic, and explicit opt-ins").
- Dùng session/cookie cá nhân cho X, Reddit, Xiaohongshu: có thể vi phạm điều khoản nền tảng — người dùng tự chịu (README không bàn điều này).
- `--publish` đưa library lên public by default khi bật — cần cân nhắc.
- Chất lượng brief phụ thuộc model rerank; không có benchmark độc lập (chưa xác minh).

## Dùng được cho code-ladder?

Có, hai chỗ: (1) nghiên cứu cho `news/<yyyy>/W<ww>.md` và cho phần "tech news / trending" của repo — thay vì mở 6 tab; (2) làm ví dụ cho track `llm` về "agent + nhiều nguồn dữ liệu + chấm điểm". Không dùng cho pipeline video.

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 9 phút
- Tiêu đề: "Một agent, 20 nguồn: vì sao không AI nào tìm được hết Reddit, X và TikTok?"
- Dàn ý:
  1. Mồi: trước buổi họp, bạn mở 6 tab và đọc 90 phút; agent làm trong 2 phút.
  2. Hứa: xem xong bạn hiểu kiến trúc "nhiều vườn có tường, một agent bắc cầu" và cách chấm điểm nguồn.
  3. Giải thích + sơ đồ động: chủ đề → toả 20 nguồn (mỗi nguồn cần loại quyền khác nhau).
  4. Sơ đồ động: các item chảy vào cluster "cùng một câu chuyện", rồi qua bộ chấm điểm tương tác.
  5. Code/demo: `last30days.py "<topic>" --emit=json` và cấu trúc `skills/last30days/` (chưa chạy thử).
  6. So sánh: last30days vs Perplexity vs tự mở tab.
  7. Lỗi hay gặp: quên rằng rerank gửi snippet lên provider; dùng key trả tiền mà không biết; publish library public.
  8. Chốt: giá trị nằm ở cầu nối + chấm điểm, không ở "search tốt hơn".
- Sơ đồ động cần vẽ: các nguồn có tường (auth) và luồng item → cluster → score → brief.

## Nguồn

- https://github.com/mvanhorn/last30days-skill
- https://github.com/mvanhorn/last30days-skill/blob/main/CONFIGURATION.md (đường dẫn theo README, chưa mở)
- https://github.com/mvanhorn/last30days-skill/blob/main/docs/reference/json-export.md (đường dẫn theo README, chưa mở)
