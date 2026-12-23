# Plan: video L0 llm/core

Spec: `docs/specs/2026-12-23-l0-videos-llm.md`, khung chung
`docs/specs/2026-12-23-l0-videos-design.md`. Branch: `feat/l0-videos` (worktree
`.worktrees/l0-videos`). Plan này chạy **trước** ba track còn lại.

## Phân công (Q, 2026-12-23: chia việc với opus-video-1)

| Ai | Việc |
|---|---|
| Lead (`code-ladder-47`) | A1–A4, A6, A7; bài 001–006; kiểm bài của opus-video-1 |
| `opus-video-1` | A5; bài 007–012 (lời đọc, storyboard, minh hoạ, rồi dựng khi A6 xong) |

Cả hai dùng auto-compact. Sau khi compact: đọc lại plan này, spec, rồi
`PLAN-<fmt>.md` của bài đang làm. Render chạy lần lượt (HyperFrames tự xếp hàng).

## Xong một video thì đưa vào `master` ngay (Q, 2026-12-23)

Một video xong khi Step 12–21 đạt và lead đã kiểm độc lập (phần đầu Step 22).

1. Trong worktree: `git add` từng đường dẫn của video đó (thư mục production, mục
   mới trong `library/index.json`, plan này), commit
   `feat(video): add llm/core <nnn> <short|long> video`.
2. Merge vào `master` ở checkout chính:
   `git -C /home/tan-le/Documents/code-ladder merge --no-edit feat/l0-videos`.
   Agent khác cũng commit trên `master`: nếu merge báo lỗi thì dừng, không ép.
3. Chép MP4 và SRT sang `video-engine/out/llm/L0-beginner/` của checkout chính
   (file media không vào git). Không push.

## Quy ước storyboard của đợt này

- Nguồn duy nhất là `STORYBOARD-<fmt>.md` trong thư mục production; công cụ sinh
  `assets/voice-<fmt>.txt` và `index.html` từ đó. Không sửa tay hai thứ này.
- Khung file: `video-engine/templates/storyboard.md`. Slot của cảnh nhiều mục:
  `video-engine/scenes/board/spec.md`. `slots` là JSON trên **một dòng**.
- Giọng đọc khoảng 3,9 âm tiết mỗi giây. Video ngắn: mỗi cảnh 6–12 s (20–43 âm
  tiết). Video dài: mỗi cảnh 10–25 s (36–94 âm tiết). `hook`, `react`, `intro`
  được ngắn hơn; `react` tối đa 3 s (dưới 9 âm tiết).
- `duration` ban đầu = số âm tiết / 3,9 + 0,8; công cụ ghi lại số thật sau khi
  thu giọng. `intro` không có `voiceover`: 1,5 s (`short`) hoặc 3,6 s (`long`).
- Video ngắn: `hook` → `intro` short → 5–9 cảnh → `cta`, tổng 60–180 s.
  Video dài: `hook` → `title` → `intro` long → các khối → `cta`, tổng từ 5 phút,
  nghĩa là từ khoảng 1.050 âm tiết. Một `react` mỗi 60–110 s.
- Cảnh nhiều mục ở cả hai định dạng dùng `board`. `compare`, `stat`, `summary`,
  `diagram` cũ chỉ dùng cho 9:16. `hook`, `title`, `analogy`, `react`, `cta` dùng
  được cả hai.
- Số trong lời đọc viết bằng chữ ("bốn mươi lăm phần trăm"); trên hình viết số.

## Phần A: công cụ

- [x] A1. Baseline: 105 test, 1 test đỏ có sẵn (thiếu file nhạc nền trên máy).
- [x] A2. `scaffold`: định dạng thứ hai, `STORYBOARD-<fmt>.md` (test trước).
- [x] A3. `tts.py --lines`: mỗi dòng một wav, giữ lại dòng không đổi.
- [x] A4. Cảnh `board` cho 9:16 và 16:9, vào `scene-catalog.json`.
- [x] A5. `react`, `cta`: bố cục 16:9.
- [x] A6. `video_tools.build_project` (test trước): giọng, mốc từ, `index.html`.
- [x] A7. Cập nhật skill, `AGENTS.md`, `docs/video-workflow.md` theo công cụ mới.

## Phần B: video thử

- [x] B1. Bài 001 bản ngắn, đủ 22 step, lead xem ảnh khung. Sửa cảnh nếu cần.
- [ ] B2. Bài 001 bản dài.

## Phần C: các bài 002–012

Mỗi bài: lời đọc → storyboard → giọng → dựng → kiểm → render → master, bản ngắn
rồi bản dài.

## Tạm dừng (Q, 2026-12-23)

Q yêu cầu: xong video đang làm thì dừng, merge vào `master` và push. Khi làm tiếp:

- Giọng thật khoảng 4,4 âm tiết mỗi giây, nhanh hơn mức 3,9 ở trên. Bản dài cần từ
  khoảng 1.250 âm tiết để đủ 5 phút: 001 (1.113) và 002 (1.088) phải thêm cảnh.
- Hình SVG và file âm thanh trong `library/` không vào git; bản gốc nằm trên máy.
- Cảnh `react` 9:16: câu hai dòng chạm mép dưới thẻ, giữ `react.caption` trong một
  dòng (khoảng 20 ký tự).
- Lệnh cho mỗi video: `build_project` → `xfade` → `check` → `snapshot` → `render` →
  `frame_check` → `loudness master` → `srt` (bản dài).

## Tiến độ

| Bài | Ngắn | Dài | Bằng chứng |
|---|---|---|---|
| 001 what-is-generative-ai | xong, chờ Q xem | storyboard xong | ngắn: 68,4 s, 1080×1920, `OK: 68 khung, không lỗi`, `[DAT] I=-14.00 LUFS, TP=-2.80 dBTP` |
| 002 how-llm-works | storyboard xong | storyboard xong | chưa thu giọng |
| 003 llm-limits | todo | todo | |
| 004 choosing-ai-tools | todo | todo | |
| 005 ai-fluency-4d | todo | todo | |
| 006 dividing-work-with-ai | todo | todo | |
| 007 writing-prompts | xong, chờ Q xem | storyboard xong | ngắn: 68,9 s, 1080×1920, `OK: 69 khung, không lỗi`, `[DAT] I=-14.00 LUFS, TP=-3.90 dBTP` |
| 008 checking-ai-answers | storyboard xong | storyboard xong | chưa render |
| 009 responsible-ai-use | storyboard xong | storyboard xong | chưa render |
| 010 what-is-ai-agent | storyboard xong | storyboard xong | chưa render |
| 011 what-is-mcp | storyboard xong | storyboard xong | chưa render |
| 012 project-ai-study-buddy | storyboard xong | storyboard xong | chưa render |
