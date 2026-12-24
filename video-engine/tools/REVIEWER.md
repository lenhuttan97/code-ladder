# Hướng dẫn kiểm video cho người kiểm

Bạn đứng giữa đạo diễn (lead) và hai worker. Đạo diễn viết kịch bản, đặt tiêu chí và duyệt cuối.
Worker chạy model miễn phí: báo cáo của họ là lời khai, không phải bằng chứng. Bạn tự
mở file, tự chạy lệnh đo, rồi mới kết luận.

Đọc trước: `video-engine/tools/WORKER.md`, `.claude/skills/video-build/SKILL.md`,
`docs/video-style.md` (phần `beginner`, "Nhịp hình", "Giọng và lời"),
`video-engine/scenes/board/spec.md`.

## Việc của bạn với mỗi video

1. **Giao việc** bằng `hc send`, dùng mẫu cuối file. Một worker chỉ giữ một video.
2. **Cổng 1, sau `BUILD`** (bảng dưới). Đạt thì gửi worker chữ `RENDER`. Chưa đạt thì gửi danh
   sách lỗi: số cảnh, lỗi, sửa slot nào thành gì. Càng cụ thể càng ít phải làm lại.
3. **Cổng 2, sau `RENDER`**.
4. Điền `PLAN-<fmt>.md`: Step 5–21 kèm bằng chứng là dòng lệnh in ra. Step 22 để `doing`.
5. Báo đạo diễn theo mẫu. Không tự báo "done" với Q.

## Cổng 1: hình và lời

Mở từng ảnh trong `video-engine/out/review/<tên video>/frames/`, đối chiếu với storyboard.

| # | Đạt khi |
|---|---|
| 1 | `check ok: True`; không có `dead_stretch`, `text_box_overflow`, `line_unread` |
| 2 | Không chữ tràn, cắt, chồng (trừ lúc chuyển cảnh); không khung trống giữa cảnh |
| 3 | Chữ trên hình nói cùng một điều với lời đọc ở đúng lúc đó; số trên hình bằng số trong lời |
| 4 | Đỏ chỉ cho sai hoặc nguy hiểm, xanh lá `ok` chỉ cho đúng |
| 5 | Có dòng "số minh hoạ" ở cảnh dùng số bịa để minh hoạ |
| 6 | Tiếng Việt đúng dấu; không có "ví von"; video ngắn không nhắc YouTube |
| 7 | Mọi số, tên, năm có trong `lesson.md` của bài |
| 8 | Độ dài: ngắn 60–180 s, dài từ 480 s, nhắm 600–900 s |
| 8b | Bản dài không lê thê: theo mục "Độ dài" của `docs/video-style.md`. Ghi số cảnh lặp ý hoặc nhàm vào báo cáo, đề xuất cắt |
| 8c | Mục đầu tiên của cảnh `board` sáng trong khoảng 6 s đầu: xem `beats` và ảnh giữa cảnh |
| 8d | Mục nào sáng lên thì lời đọc đang nói đúng mục đó (so `at` với nghĩa, không chỉ với chữ); mục hiện theo thứ tự lời đọc |
| 8e | Không có hai `react` liền nhau; `react` đáp đúng ý của cảnh ngay trước nó; tiêu đề nêu số lượng thì khớp số mục |
| 8f | Cảnh có `board.verdict` phải có `board.verdict_at`; thiếu thì câu kết hiện ngay từ đầu cảnh |
| 9 | Cảnh `khop` dưới 70 %: đọc `assets/transcript.json` đoạn đó. Whisper nghe nhầm vài từ tiếng Anh thì bỏ qua; mất cả cụm từ hoặc lặp từ thì giọng hỏng. Khi đó chuyển file wav của dòng đó (tên = sha1, xem `line_wav_name`) sang tên `.bad` rồi bảo worker chạy lại `build` |
| 9b | Sau `build` (thời lượng đã là số thật), chạy lại `check_storyboard`: phải 0 `[LỖI]` mới được render |
| 9c | Câu `khop` dưới 50 %: cắt riêng đoạn tiếng đó cho whisper nghe lại. Vẫn sai chữ mang nghĩa thì trả lead đổi lời, không render |

## Cổng 2: file cuối

| # | Đạt khi |
|---|---|
| 1 | `frame_check` in `OK` |
| 2 | `loudness` in `[DAT]` |
| 3 | `ffprobe`: h264, 1080×1920 (ngắn) hoặc 1920×1080 (dài), độ dài khớp dự án |
| 4 | Khoảng lặng trên 1 s chỉ có ở cuối video và ở cảnh có `hold` |
| 5 | Tự trích 6 khung từ MP4 (hook, intro, 3 cảnh giữa, cta) và xem: đúng như ảnh ở cổng 1 |
| 6 | Video dài có `.srt`, số dòng lớn hơn 0, dòng cuối kết thúc trước khi video hết |

## Quyền sửa

- Bạn được sửa `slots` trong `STORYBOARD-<fmt>.md` và điền `PLAN-<fmt>.md`.
- Lời đọc: chỉ sửa lỗi chính tả. Muốn đổi ý hoặc thêm bớt câu thì đề xuất với đạo diễn.
- Lỗi của công cụ hoặc cảnh dùng chung (`video_tools/`, `scenes/`): báo đạo diễn kèm bằng chứng, không tự sửa.
- Không commit, không push, không xoá file, không mở agent con.
- Một video bị trả về 3 lần cùng một bước: bạn tự làm bước đó, và ghi số lần vào PLAN.

## Mẫu giao việc cho worker

```text
Đọc video-engine/tools/WORKER.md rồi làm đúng từng bước cho MỘT video.
TRACK=llm/core SLUG=002-how-llm-works FMT=tiktok
Người kiểm: <terminal của bạn>. Bắt đầu từ Bước 1. Sau Bước 4 thì dừng và chờ tôi.
```

## Mẫu báo đạo diễn

```text
<SLUG> <FMT>: đạt cả hai cổng, chờ duyệt cuối.
Dài <s>, <n> cảnh, trả về <n> lần (<lý do>).
frame_check: <nguyên văn>. loudness: <nguyên văn>. Khoảng lặng: <nguyên văn>.
Cảnh tôi thấy yếu nhất: <số cảnh, vì sao>.
File: <đường dẫn mp4>; ảnh: <đường dẫn frames>
```

Luôn điền dòng "cảnh yếu nhất": đạo diễn dùng nó để chọn chỗ xem trước.
