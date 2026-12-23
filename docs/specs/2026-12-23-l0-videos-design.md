# Spec: video cho các bài L0 (python, llm, dsa, java)

Date: 2026-12-23 · Level: full · Status: approved (Q giao toàn quyền ngày 2026-12-23: "không cần hỏi lại tôi, theo đúng workflow hiện tại")

## Vì sao

Các bài L0 của bốn track đã `verified` nhưng chưa có video. Q chưa có kiến thức
của các bài này, nên mỗi video phải dạy được cho một người bắt đầu từ số không.
Người xem thử đầu tiên là Q.

## Kết quả khảo sát L0 (2026-12-23)

| Track | Số bài L0 | Trạng thái bài | Video đã có |
|---|---|---|---|
| python/core | 11 (001–011) | 11 `verified` | 0 |
| llm/core | 12 (001–012) | 12 `verified` | 0 |
| dsa/core | 8 (000–007) | 8 `verified` | 0 |
| java/core | 11 (000–010) | 10 `verified`, 000 `scripted` | 000 chỉ có kịch bản cũ (đã dừng) |

## Thứ tự

1. Viết spec và plan: python → llm → dsa → java.
2. Làm video: llm/core trước, từ bài 001 đến 012. Ba track còn lại làm sau, theo
   plan riêng của chúng.

## Phạm vi mỗi bài

- Một **video ngắn** (9:16, 60–180 s, giải trọn một vấn đề) và một **video dài**
  (16:9, nhắm 10–15 phút, tối thiểu 8, dạy đủ mục tiêu của bài, không lê thê; Q đổi từ
  5 phút ngày 2026-12-23).
- Loại `beginner`: không có cảnh `code`, `terminal`, `mistake`. Trên màn hình tối
  đa một dòng code để minh hoạ. Phần thực hành code ở lại trong `lesson.md`.
- Mỗi khái niệm có một so sánh đời thường. Thuật ngữ tiếng Anh được giải nghĩa
  ngay trong câu có nó. Mỗi video dài có một cảnh "trong thực tế" và một cảnh
  "thử ngay" (câu hỏi kèm vài giây để người xem tự trả lời).
- Nội dung chỉ lấy từ `lesson.md` và `quiz.md` của bài. Không thêm số liệu hay khẳng định
  mới. Video dài đủ thời lượng nhờ thêm ví dụ, bài làm cùng, câu hỏi ôn và lỗi hay gặp,
  không kéo dài câu. Thiếu chất liệu thì bổ sung `lesson.md` (có nguồn) trước.

## Quy trình và quyền duyệt

Theo 22 step của `docs/specs/2026-12-19-video-skills.md`, mỗi video một
`PLAN-<fmt>.md`. Q đã dặn không hỏi lại, nên ở Step 4 và Step 11 lead tự duyệt
theo tiêu chí của step và ghi vào "Q decisions" là *lead duyệt theo uỷ quyền
2026-12-23*. Step 22 vẫn để `waiting-Q`: Q xem file MP4, vì đăng video là việc
của Q. `lesson.md` chuyển `recorded` khi cả hai bản render đã qua kiểm tra.

## Các cách làm đã cân nhắc

| Cách | Được | Mất |
|---|---|---|
| A. Dựng tay từng dự án như video mẫu 019 | không thêm công cụ | 84 dự án, mỗi dự án 10–30 cảnh; dễ sai mốc |
| **B. `STORYBOARD-<fmt>.md` là nguồn, công cụ dựng dự án từ nó** (chọn) | một nguồn; sửa lời là dựng lại được; mốc khớp giọng | viết một công cụ nhỏ và một cảnh mới |
| C. Engine khác | có thể đẹp hơn ở vài cảnh | trái quy trình hiện tại, phải cài thêm |

## Thay đổi ở video-engine

1. Cảnh mới `board`: thẻ, hàng, đoạn chat, thanh xác suất, chuỗi bước, hai cột.
   Mỗi mục hiện ra đúng từ được đọc (`at`). Các cảnh cũ có nhịp cố định trong 8 s
   nên không theo được lời dài.
2. Bố cục 16:9 cho `react` và `cta` (video dài cần, trước đây chỉ có 9:16).
3. `video_tools.scaffold` làm được định dạng thứ hai trong cùng thư mục
   production, và không báo lỗi khi đã có `PLAN-<fmt>.md` (tạo ở Step 1).
4. `video_tools.build_project`: đọc storyboard, giọng từng dòng và mốc từ, rồi
   sinh `index.html`. Một loại cảnh dùng nhiều lần được chép thành bản riêng.
5. `voice/tts.py --lines`: thu mỗi dòng một file, chỉ thu lại dòng đã đổi.

## Tiêu chí chấp nhận

- Mục "Tiêu chí đạt của một video" trong spec 2026-12-19.
- Video dài nhắm 10–15 phút, tối thiểu 8 phút, không có cảnh lặp ý; video ngắn 60–180 s và không nhắc YouTube.
- Người mới xem xong làm được phần "Mục tiêu" của bài mà không cần đọc lesson.
- Mọi con số, tên riêng, ngày tháng trong lời đọc có trong `lesson.md`.

## Ngoài phạm vi

Đăng video, thumbnail, nhạc nền, bài L1 trở lên, sửa nội dung `lesson.md` (nếu
thấy sai thì sửa lesson trước rồi mới làm lại kịch bản).
