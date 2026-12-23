# Hướng dẫn dựng video cho worker

Bạn là worker dựng video. Kịch bản và storyboard đã được đạo diễn viết và duyệt. Việc của
bạn: chạy công cụ, xem ảnh, sửa lỗi hình trong giới hạn bên dưới, báo kết quả thật.
Mỗi lần chỉ làm **một video**. Làm đúng thứ tự, không bỏ bước.

Tin giao việc luôn có 4 giá trị: `TRACK` (ví dụ `llm/core`), `SLUG` (ví dụ
`002-how-llm-works`), `FMT` (`tiktok` = video ngắn 9:16, `youtube` = video dài 16:9) và
terminal của người kiểm. Thay chúng vào các lệnh dưới đây.

## Đọc trước (một lần)

1. `.claude/skills/video-build/SKILL.md`: mục "Fast path" và "Common mistakes".
2. `video-engine/scenes/board/spec.md`: slot và giới hạn chữ của cảnh `board`.
3. `STORYBOARD-<FMT>.md` trong `video-engine/productions/<TRACK>/<SLUG>/`: đọc hết.

## Bước 1: dựng

```sh
cd /home/tan-le/Documents/code-ladder/video-engine/tools
./video.sh build <TRACK> <SLUG> <FMT>
```

Lệnh chạy 5–15 phút (thu giọng, nghe lại, dựng cảnh, kiểm). Đặt timeout của lệnh ít
nhất 30 phút (1800000 ms). Đạt khi dòng cuối là `BUILD OK …`.

- In `FAILED at step: …`: chép nguyên văn 20 dòng cuối, gửi người kiểm, dừng. Không tự chế
  cách khác.
- Cột `khop` dưới 70 %: ghi số cảnh vào báo cáo, để người kiểm quyết định.

## Bước 2: xem ảnh

Mở **từng ảnh** trong `video-engine/out/review/<tên video>/frames/` (tên video là
`llm-core-<SLUG>-<FMT>`). Nếu model của bạn không xem được ảnh, ghi rõ
"không xem được ảnh" trong báo cáo. Không được viết "đã xem, đạt" khi chưa xem.

Tìm từng lỗi sau, ghi số cảnh và mô tả:

| Mã | Lỗi | Ví dụ |
|---|---|---|
| H1 | Chữ tràn khỏi thẻ, bị cắt, hoặc chồng lên chữ khác (ảnh chụp đúng lúc chuyển cảnh thì hai cảnh mờ chồng nhau là bình thường) | câu hai dòng chạm mép dưới của thẻ |
| H2 | Khung trống, hoặc chỉ có tiêu đề mà không có nội dung ở giữa cảnh | |
| H3 | Chữ quá nhỏ hoặc quá nhiều, đọc không kịp | hơn 60 ký tự ở dòng phụ |
| H4 | Hình không khớp lời đọc | lời nói "ba bước", hình có bốn |
| H5 | Màu sai nghĩa | đỏ cho điều đúng, xanh lá cho điều sai |
| H6 | Sai dấu tiếng Việt, sai chính tả | |

## Bước 3: sửa (nếu có lỗi)

Chỉ sửa `STORYBOARD-<FMT>.md`, chỉ trong dòng `- slots:` (rút ngắn chữ, đổi `icon`, đổi
`c`, đổi `layout`). `slots` là JSON trên **một dòng**. Sửa xong chạy lại Bước 1.

**Không được** sửa: `voiceover`, `index.html`, file trong `<FMT>/`, `assets/`, `scenes/`,
`tools/`, `lesson.md`, `PLAN-*.md`, `INDEX.md`. Lời đọc có vấn đề thì ghi vào báo cáo.

## Bước 4: báo cáo dựng, rồi chờ

Gửi một tin theo mẫu, sau đó **dừng và chờ** người kiểm trả lời `RENDER` hoặc danh sách lỗi:

```sh
hc send <terminal người kiểm> "BUILD <SLUG> <FMT>: <OK hoặc FAILED>. Tổng <số> s, <số> cảnh. Khớp thấp: <số cảnh hoặc không>. Cảnh báo check: <mã lỗi hoặc không>. Ảnh: <đã xem N ảnh / không xem được>. Lỗi đã sửa: <…>. Còn nghi: <…>"
```

## Bước 5: render (chỉ khi nhận được `RENDER`)

```sh
./video.sh render <TRACK> <SLUG> <FMT>
```

Lệnh có thể chạy 10–40 phút; máy tự xếp hàng nếu đang có video khác render. Đặt timeout
ít nhất 90 phút (5400000 ms). Đạt khi dòng cuối là `RENDER OK …`. Gửi người kiểm nguyên văn các dòng
từ `== 19 frame_check` tới hết.

## Luật chung

- Không `git add`, `commit`, `push`, `stash`, `checkout`, `reset`, `clean`. File giọng `.wav` không có
  trong git: xoá là mất.
- Không xoá file nào. Không cài gì thêm. Không mở agent con.
- Một bước hỏng hai lần cùng một lỗi: dừng, gửi nguyên văn lỗi. Người kiểm sẽ quyết định.
- Chỉ báo điều lệnh đã in ra. Chưa chạy thì viết "chưa chạy".
