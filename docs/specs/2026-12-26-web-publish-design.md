# Spec: web công khai bài giảng Code Ladder

Ngày: 2026-12-26. Quy trình: Spec-Driven, mức full. Giai đoạn: Specify + Clarify.
Kiến trúc, dữ liệu và chia việc nằm ở plan, viết sau khi spec này được duyệt.

## 1. Mục đích

Một web công khai đăng bài giảng, quiz và code ví dụ, để mô tả video YouTube và TikTok
dẫn link tới đúng bài. Người xem video mở link là đọc được bài, tự làm quiz, chép code.

## 2. Quyết định đã chốt

- Viết bằng React, dùng Next.js xuất trang tĩnh.
- Deploy trên Vercel gói miễn phí.
- Mã web nằm trong repo này.
- Chỉ hiện bài đã viết. Track chưa có bài thì không hiện; level chưa có bài chỉ hiện dòng mờ
  "chưa có bài" khi nó nằm giữa hai level có bài.
- Cấu trúc và thứ tự bám sát track và roadmap.
- Ba chế độ giao diện: light, dark, system.
- Web có tiếng Việt và tiếng Anh; bản đầu chỉ làm tiếng Việt.
- Thiết kế đơn giản, cố định một bộ để sau này dễ chuyển đổi; không tốn nhiều thời gian ở bản đầu.
- Dùng lại sơ đồ và cảnh 3D đã làm cho video, chỉ khi giúp bài dễ hiểu hơn; không lấy hết.
- Có lời miễn trừ trách nhiệm: dialog, chân trang và trang Giới thiệu.
- Web không chỉ ra GitHub hiện tại: không link, không tên tài khoản. Tên web vẫn là "Code
  Ladder" dù trùng tên repo đang công khai (Q chấp nhận người xem có thể tìm ra). Địa chỉ Vercel
  không chứa tên tài khoản GitHub.
- Làm hai đợt. Đợt 1: trang, bài, quiz, code, giao diện, dialog, video YouTube. Đợt 2: sơ đồ
  bước 2D và 3D từ video.

## 3. Các cách đã cân nhắc

| Cách | Được | Mất | Kết quả |
|---|---|---|---|
| Next.js xuất tĩnh | mỗi bài một trang HTML riêng, preview link và tìm kiếm tốt | nặng hơn Vite | **chọn** |
| Vite + React Router | đơn giản, nhẹ | mọi link chung một HTML, preview và SEO yếu | loại |
| Astro + React | trang nhẹ nhất | không phải React thuần | loại |

## 4. Người dùng và câu chuyện

- Người xem video: mở link trong mô tả, tới đúng bài, đọc được trên điện thoại.
- Người học: chọn một track, học theo thứ tự roadmap, sang bài trước và bài sau.
- Người học: trả lời quiz trong đầu rồi mở đáp án.
- Q: viết hoặc sửa bài trong `tracks/`, đưa lên là web tự cập nhật, không nhập lại nội dung.
- Q: lấy được link của một bài để dán vào mô tả video.

## 5. Phạm vi

### Trang

1. Trang chủ: các nhóm và track đã có bài, số bài mỗi track.
2. Trang track: các level theo thứ tự L0–L4, mục tiêu từng level, danh sách bài theo thứ tự roadmap.
3. Trang bài: nội dung bài, bài học trước (có link), code ví dụ, quiz, bài trước và bài sau,
   video khi bài đã có; đợt 2 thêm mô phỏng 2D hoặc 3D khi bài được chọn cảnh.
4. Trang Giới thiệu: web là gì và lời miễn trừ trách nhiệm đầy đủ, lấy theo README (bỏ phần
   nhắc repo). README chưa có điều khoản dùng lại nội dung, nên trang chưa nêu.
5. Trang 404.

Mọi trang có chân trang với một dòng lưu ý và link tới trang Giới thiệu.

### Ngôn ngữ

- Bản đầu chỉ tiếng Việt, chưa có nút đổi ngôn ngữ.
- Chừa sẵn chỗ cho tiếng Anh: chữ của giao diện nằm một nơi, không viết rải trong trang.
- Link tiếng Việt không có tiền tố; tiếng Anh sau này thêm `/en/...`. Link tiếng Việt đã dán vào
  mô tả video không phải đổi (người viết spec tự quyết).
- Nội dung tiếng Anh và cách lưu bản dịch là việc của spec sau.

### Link

- Dạng `/<group>/<track>/<nnn>-<slug>`, ví dụ `/java/core/001-jdk-setup`.
- Link đã công bố không đổi. Repo giữ danh sách link đã công bố; một link trong đó biến mất
  (đổi tên, đổi số bài) mà không có chuyển hướng thì build dừng. Next.js xuất tĩnh không hỗ
  trợ `redirects`, nên chuyển hướng khai ở phía Vercel.

### Nội dung

- Lấy từ `tracks/`, `roadmap/` và các cảnh được chọn trong storyboard (mục "Sơ đồ từ video").
  `lesson.md` vẫn là nguồn duy nhất; không sửa bài chỉ để hợp với web.
- Bài hiện khi `status` là `verified`, `scripted`, `recorded` hoặc `published`; `draft` thì ẩn.
- Không hiện trường `sources` và `license_note` của bài.
- Từ roadmap chỉ lấy: tên level, dòng "Mục tiêu bậc", và các cột số bài, bài, mục tiêu, học
  trước. Phần còn lại (nguồn, tên sách, đường dẫn trên máy, ghi chú nội bộ) không lấy. Vài
  dòng mục tiêu bậc có ghi chú làm video thì sửa tay.
- Mô tả cho preview link lấy từ cột "Mục tiêu" của roadmap.
- Bài `llm/core/005-ai-fluency-4d` theo giấy phép CC BY-NC-SA 4.0: thông báo giấy phép trong
  nội dung bài và quiz phải luôn hiện; trang bài này không bao giờ gắn quảng cáo.
- Một "bài" là thư mục có `lesson.md`; thư mục chỉ có `code/` thì bỏ qua. Track của bài lấy
  theo đường dẫn, không theo frontmatter.
- Sơ đồ ASCII giữ đúng cột, cuộn ngang trên màn hẹp. Sơ đồ Mermaid được vẽ ra hình.
- Code trong bài và file code ví dụ có tô màu cú pháp và nút chép.
- File code: ẩn file kết quả mong đợi (`*.expected` và thư mục `expected/`), file nhị phân và file lớn hơn 50 KB.
  File `you_do*` (nhiều file là lời giải) nằm trong mục "Lời giải" đóng sẵn.
- Quiz: mỗi câu mở đáp án riêng; không chấm điểm, không lưu.

### Video

- Khi `video.youtube` trong `lesson.md` có link, trang bài nhúng trình phát YouTube ở đầu bài.
  Thêm link rồi deploy lại là có, không sửa code web.
- Trình phát chỉ tải khi người đọc bấm vào (trang nhẹ, chưa bấm thì không gọi YouTube), dùng
  `youtube-nocookie.com` (người viết spec tự quyết).
- Khi `video.tiktok` có link, trang hiện link mở TikTok, không nhúng.
- Chưa có link thì không hiện gì.

### Sơ đồ từ video (đợt 2)

Mỗi bài chỉ lấy cảnh giúp hiểu bài. Mặc định không lấy cảnh nào; mỗi cảnh được lấy phải ghi
vào một danh sách chọn trong repo.

| Nội dung cần giải thích | Dùng |
|---|---|
| Danh sách luật, định nghĩa ngắn | không thêm hình |
| Cấu trúc hoặc quan hệ cố định | sơ đồ ASCII hoặc Mermaid sẵn có trong bài |
| Trạng thái đổi qua từng bước | cảnh 2D `board` kiểu `flow`, bấm từng bước |
| Lớp chồng, chiều sâu, khối di chuyển | cảnh `scene-3d` (`stack`, `boxes`), bấm từng bước |

- Cảnh lấy từ bản video dài. Chỉ vẽ lại `board` kiểu `flow` và `scene-3d`.
- Người đọc bấm từng bước; mỗi bước hiện chữ của mục đó, kèm chú thích ngắn viết tay trong
  danh sách chọn nếu cần. Không dùng lời đọc: storyboard chỉ có một đoạn lời cho cả cảnh và
  viết theo cách phát âm cho giọng máy (ví dụ "a chấm txt").
- Thiết bị không chạy được WebGL thì thấy nội dung cảnh 3D dưới dạng danh sách.
- `video-engine/` không lên GitHub, nên cảnh đã chọn được xuất ra một thư mục trong repo này
  (chạy trên máy Q) rồi mới deploy.
- Chọn cảnh cho 2–3 bài mẫu, Q xem rồi mới làm tiếp các bài khác. 3D chỉ tải ở trang có cảnh.

Đã xem để tham khảo (2026-12-26): VisuAlgo cho bấm từng bước khi trạng thái thay đổi
(https://visualgo.net/en/list); javascript.info (https://javascript.info/event-loop) và
Refactoring Guru (https://refactoring.guru/design-patterns/observer) dùng hình tĩnh cho cấu
trúc cố định; không trang nào đã đọc dùng 3D.

### Miễn trừ trách nhiệm

Câu dự thảo, Q sửa khi duyệt: "Đây là ghi chép học tập cá nhân, soạn với sự hỗ trợ của AI,
có thể sai hoặc đã cũ. Hãy kiểm tra lại với tài liệu chính thức; bạn tự chịu trách nhiệm khi
dùng nội dung và code ở đây."

Dialog hiện ở mọi trang, có một nút "Tôi đã hiểu":

| Tình huống | Dialog |
|---|---|
| Mở web lần đầu (gõ địa chỉ, bookmark, link) | hiện |
| Đi từ domain khác vào (YouTube, TikTok, Google) | hiện, kể cả đã bấm trước đó |
| Chuyển trang trong web, mở link nội bộ ở tab mới | không |
| Reload, nút back hoặc forward, sau khi đã bấm | không |
| Reload khi chưa bấm | hiện lại |
| Tắt browser, mở lại | hiện ở lần đầu |

- Ghi nhớ bằng cookie phiên (hết khi tắt browser), không lưu gì khác.
- Luật, chạy một lần mỗi khi tải trang (không chạy khi chuyển trang trong web): nếu kiểu điều
  hướng là `navigate` và domain nguồn khác domain web thì xoá cookie; sau đó không có cookie
  thì hiện dialog; bấm nút thì ghi cookie. Reload vẫn giữ domain nguồn cũ nên phải xét kiểu
  điều hướng. Ngoại lệ chấp nhận: mở link nội bộ ở tab mới trước khi bấm thì vẫn hiện.
- Giới hạn đã biết: browser bật "tiếp tục từ lần trước" hoặc điện thoại không tắt hẳn browser
  thì cookie phiên còn sống, nên dialog không hiện lại khi mở trực tiếp. Một số app không gửi
  domain nguồn; khi đó chỉ còn quy tắc "lần đầu".
- Dialog không làm mất nội dung trang tĩnh, nên preview link và tìm kiếm không đổi.

### Thiết kế

Loại: web đọc tài liệu học, không phải trang quảng cáo. Việc chính của mỗi trang là đọc bài và
biết mình đang ở đâu trên lộ trình. Người dùng chính: mở từ app YouTube hoặc TikTok trên điện thoại.

**Điểm nhận diện duy nhất: cái thang.** Level L0–L4 là thứ tự thật, nên trang track vẽ một
đường dọc liền với mỗi level là một bậc thang, bài nằm trên bậc của nó. Trang bài có một thang
thu nhỏ chỉ level hiện tại. Mọi phần còn lại giữ yên tĩnh.

#### Màu

Token hai lớp: màu gốc, rồi token theo vai trò (`--bg`, `--surface`, `--text`, `--muted`,
`--link`, `--line`, `--ok`, `--warn`, `--err`). Trang chỉ dùng token vai trò.

| Vai trò | Dark (lấy từ theme video) | Light |
|---|---|---|
| `--bg` | `#0f1b2d` | `#f5f8fc` |
| `--surface` | `#17283f` | `#ffffff` |
| `--text` | `#e8eef7` | `#0f1b2d` |
| `--muted` | `#93a6c2` | `#4d607d` |
| `--link` | `#4fc3f7` | `#1f5fbf` |

Toàn web dùng một khung màu duy nhất, chỉ khác giữa light và dark; không có màu riêng theo
ngôn ngữ hay track. Thang, dấu level và viền nhấn dùng `--link`.

| Trạng thái | Dark | Light |
|---|---|---|
| `--ok` | `#3ddc84` | `#146c43` |
| `--warn` | `#ffc857` | `#805500` |
| `--err` | `#ff5c6c` | `#b4232f` |
| `--line` | `rgba(147,166,194,0.22)` | `rgba(15,27,45,0.14)` |

Các cặp chữ trên nền đã tính đạt tương phản tối thiểu 4.5:1 (`--line` là đường kẻ trang trí,
không phải chữ).

Khối code luôn nền tối (`#0a1422`) ở cả hai giao diện, dùng đúng bảng màu cú pháp VS Code
Dark Modern như trong video, để người xem video nhận ra ngay.

#### Chữ

| Vai trò | Font | Cỡ |
|---|---|---|
| Tiêu đề | EB Garamond | 32 / 24 / 20 px (điện thoại: 28 / 22 / 19) |
| Nội dung | Inter | 17 px, giãn dòng 1.7, tối đa 70 ký tự mỗi dòng |
| Code, sơ đồ ASCII | JetBrains Mono | 14–15 px; sơ đồ giãn dòng 1.35, tắt ligature |

Font tự chứa trong web (giấy phép OFL), không gọi Google Fonts.

#### Bố cục

Một cột đọc, căn trái. Khoảng cách theo bội số của 4 px. Không chia nội dung thành thẻ bo góc
giống nhau; dùng khoảng trắng và đường kẻ khi cần tách.

Trang track:

```
python / core
│
●─ L0 Beginner  đọc và chạy được chương trình đơn giản
│    000  Python là gì
│    001  Cài đặt Python
│
●─ L1 Junior    ...
│    012  ...
```

Trang track và trang bài có sidebar: danh sách mọi track, track đang xem mở ra theo thang
level. Từ 1100 px sidebar là cột trái cố định; hẹp hơn mở bằng nút "Danh sách bài".

Trang bài, từ 1100 px:

```
┌ header: Code Ladder · track · nút giao diện ─────────────┐
│ danh sách bài   │ tiêu đề, level, bài học trước │ mục    │
│ cùng track      │ video (khi có)                │ trong  │
│ (thang thu nhỏ) │ nội dung · sơ đồ · code       │ bài    │
│                 │ quiz                          │        │
│                 │ ← bài trước     bài sau →     │        │
└──────────────────────────────────────────────────────────┘
```

Dưới 1100 px chỉ còn cột giữa: danh sách bài mở bằng nút "Danh sách bài", mục trong bài thu
thành một khối gập ở đầu bài.

Trang chủ: tên web, một câu giới thiệu, rồi danh sách track theo nhóm (tên, số bài, các level
đã có). Không có ảnh bìa lớn, không có khẩu hiệu.

#### Thành phần

| Thành phần | Quy tắc |
|---|---|
| Khối code | tên file hoặc ngôn ngữ ở trên, nút "Chép", bấm xong đổi thành "Đã chép" |
| File code ví dụ | mỗi file một mục gập được, file đầu mở sẵn |
| Bảng | cuộn ngang trong khung của nó |
| Quiz | mỗi câu một mục, nút "Xem đáp án" và "Ẩn đáp án" |
| Trình bước (2D, 3D) | khung tỉ lệ cố định, nút "Trước" và "Tiếp", "bước 2/5", câu lời đọc ở dưới; không tự chạy |
| Video | khung 16:9 giữ chỗ sẵn, không làm trang nhảy |
| Đổi giao diện | ba lựa chọn: Sáng, Tối, Theo máy |
| Dialog miễn trừ | dùng `<dialog>` gốc, mascot, tiêu đề, câu lưu ý, nút "Tôi đã hiểu", link "Giới thiệu"; focus vào nút; Esc tính là đã hiểu |
| 404 | mascot `oops`, nút "Về trang chủ" |

#### Chuyển động và tiếp cận

- Chỉ chuyển động khi người dùng bấm (mở mục, sang bước); tắt khi máy đặt giảm chuyển động.
- Vùng bấm tối thiểu 44 × 44 px; focus bàn phím luôn thấy rõ; có link "Bỏ qua tới nội dung".
- Không dùng riêng màu để báo level hay trạng thái; luôn kèm chữ.
- Icon dùng SVG, không dùng emoji.

#### Dùng lại

Font, mascot và avatar từ `video-engine/brand/` chép vào web. Cảnh 2D và 3D dùng cùng token
màu ở trên, nên đổi theo giao diện.

## 6. Ngoài phạm vi

Tài khoản, bình luận, lưu tiến độ, chấm điểm, tìm kiếm, tin công nghệ (`news/`), chạy code
trên web, CMS, bản tiếng Anh (làm sau, xem mục "Ngôn ngữ"), thống kê truy cập, quảng cáo, vẽ lại sơ đồ ASCII thành hình,
vẽ các loại cảnh video khác `board` kiểu `flow` và `scene-3d`.

## 7. Trường hợp biên và lỗi

| Trường hợp | Kết quả |
|---|---|
| Track không có bài | không hiện |
| Level không có bài, nằm giữa hai level có bài | dòng mờ "chưa có bài" |
| Level không có bài ở đầu hoặc cuối | không hiện |
| Bài có thư mục nhưng roadmap không liệt kê | build dừng, báo tên bài |
| Bài trong roadmap chưa viết | không hiện |
| Bài học trước chưa có trên web | hiện mã bài, không link |
| Bài không có file code | không có mục code |
| Quiz không tách được thành cặp câu hỏi và đáp án | build dừng, báo file (453 quiz hiện tại đều tách được) |
| Frontmatter thiếu hoặc sai | build dừng, báo file |
| Danh sách chọn trỏ tới cảnh không còn | xuất cảnh dừng, báo bài và cảnh |
| Link video không phải link YouTube hoặc TikTok hợp lệ | build dừng, báo file |
| Link không tồn tại | trang 404 có đường về trang chủ |

## 8. Tiêu chí nghiệm thu

1. Build tạo đúng một trang cho mỗi bài không phải `draft` (hiện có 453 `lesson.md`).
2. Trang track liệt kê bài đúng thứ tự roadmap; không có track rỗng; level trống ở giữa ghi "chưa có bài".
3. Không trang nào chứa `lenhuttan97` hay link tới repo này; trường `sources` và `license_note`
   không được hiển thị. Link nằm trong nội dung bài (ví dụ LeetCode) giữ nguyên.
4. Mở thẳng link một bài thấy đúng tiêu đề và mô tả trong preview.
5. Đổi light, dark, system có hiệu lực ngay, giữ sau khi tải lại.
6. Ở 360 px trang không cuộn ngang; khối code và sơ đồ cuộn trong khung của chúng.
7. (Đợt 2) Trên các bài mẫu có đủ cảnh `flow`, `stack` và `boxes` bấm từng bước được.
8. Build và deploy được trên Vercel gói miễn phí từ repo, không cần `video-engine/`.
9. Dialog đúng từng dòng trong bảng ở mục "Miễn trừ trách nhiệm"; đóng được bằng bàn phím.
10. Bài có `video.youtube` phát được video ngay trên trang; bài chưa có thì không có khung trống.
11. Cả hai giao diện: chữ đạt tương phản 4.5:1; dùng được toàn bộ web bằng bàn phím.
12. Đổi số hoặc tên một bài đã công bố mà thiếu chuyển hướng thì build dừng.
13. Trang `llm/core/005` hiện thông báo giấy phép CC.

## 9. Rủi ro

- Gói Hobby của Vercel có thể giới hạn dùng thương mại (chưa xác minh: trang fair-use không
  thấy điều khoản này, Terms of Service chưa đọc). Kênh sẽ bật kiếm tiền, nên cần đọc trước
  khi dán link lâu dài. Trang tĩnh chuyển đi nơi khác được.
- Link trong mô tả video sống lâu. Nên chốt tên miền trước khi dán; tên miền `*.vercel.app`
  vẫn chạy nếu sau này gắn thêm tên miền riêng.
