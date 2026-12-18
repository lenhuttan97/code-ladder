# Spec: `mistake`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Chỉ ra một lỗi hay gặp theo trình tự mã sai → thông báo lỗi thật → mã đã sửa, để người xem thấy hậu quả và cách sửa.

## Slots (from catalog)
- `mistake.code_wrong` — `path`, bắt buộc, đường dẫn tệp mã sai repo-relative, mẫu: `"video-engine/scenes/mistake/demo/Wrong.java"` (7 dòng, javac 21 biên dịch được nhưng chạy lỗi ở `d[3]`). Bộ dựng đọc tệp và truyền nội dung vào biến `mistake-code-wrong`; có thể truyền thẳng văn bản mã nhiều dòng.
- `mistake.error` — `text`, bắt buộc, thông báo lỗi thật (tiếng Anh, nguyên văn), mẫu: `"Index 3 out of bounds for length 3"` (Java 21: `ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3`).
- `mistake.code_fix` — `path`, bắt buộc, đường dẫn tệp mã đã sửa repo-relative, mẫu: `"video-engine/scenes/mistake/demo/Fix.java"` (7 dòng, đổi `i <= 3` thành `i < d.length`).

## Layout 9:16 (TikTok, 1080×1920)
- Vùng an toàn: y 288–1248, x 120–888, x tối đa 780 bên dưới y 840. Bố cục của kênh dùng chung: nội dung `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520`.
- Nền tràn khung 1080×1920 màu `night` (`#0F1B2D`); không dải trang trí, không vòng tròn, không dải đen.
- Cột nội dung `x 120–960`, `y 240–1380`, xếp dọc từ trên xuống, cách nhau 18 px:
  - Hàng đầu: kicker `LỖI THƯỜNG GẶP` (JetBrains Mono 38 px + sao SVG accent), chữ giữ `x ≤ 888`.
  - Thẻ mã sai (~430 px cao): nền `code`, viền 4 px, bo góc 18 px; hàng nhãn `SAI` + tên tệp (JetBrains Mono 30/28 px); mã JetBrains Mono 30 px, line-height 44 px, **tối đa 7 dòng**, tối đa 39 ký tự mỗi dòng, tô màu cú pháp theo bảng “Màu cú pháp trong khối code” của `docs/video-style.md` (helper chung `_kit/syntax.js`).
  - Hộp lỗi (~188 px cao): nền `card` (`#17283F`), viền 4 px, bo góc 18 px; nhãn `LỖI` (JetBrains Mono 30 px) và nội dung lỗi (Inter 650, 40 px, tối đa 2 dòng) lấy từ `mistake.error`.
  - Thẻ mã sửa (~430 px cao): cùng kiểu thẻ mã sai; hàng nhãn `SỬA` + tên tệp; mã JetBrains Mono 30 px, **tối đa 7 dòng**, tối đa 39 ký tự mỗi dòng, tô màu cú pháp.
- Màu trạng thái: mặc định viền/nhãn màu `muted` (`#93A6C2`); `warn` (`#FFC857`) chỉ dùng cho thẻ sai và hộp lỗi; `accent` (`#4FC3F7`) dùng cho thẻ sửa. Mỗi khung chỉ có một điểm nhấn đang bật (một trong ba khối), không dùng `accent` và `warn` cùng lúc cho hai khối khác nhau. Mã luôn giữ màu cú pháp, không tô lại toàn bộ chữ khi khối bật.
- Frame 0 có đủ ba khối (mã sai, hộp lỗi, mã sửa) và thẻ sai đang bật màu `warn`; không trống.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn trên màn hình.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang: thẻ sai bên trái, hộp lỗi ở giữa trên, thẻ sửa bên phải; hoặc xếp dọc 3 khối cùng trật tự sai → lỗi → sửa; kicker góc trên trái; chữ tối thiểu 28 px; phụ đề dưới.

## Beats
Từ neo trong lời đọc → đổi khối đang nhấn. Cảnh 8 s:
- 0 s: thẻ mã sai bật `warn` (viền + nhãn `SAI`); hộp lỗi và thẻ sửa để `muted`.
- ~1.5 s: thẻ sai tắt `warn`; hộp lỗi bật `warn` (viền, nhãn `LỖI`, chữ lỗi).
- ~3.5 s: hộp lỗi tắt `warn` (chữ lỗi về `text`); thẻ sửa bật `accent` (viền + nhãn `SỬA`).
- ~5.5 s: dòng được sửa trong thẻ sửa có dải nền `card-strong` (`#1E3350`) và vạch accent `#4FC3F7` 6 px ở lề trái; mã vẫn giữ màu cú pháp.
Không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: cả ba khối và chữ có sẵn ở frame 0; nhịp đổi trạng thái bằng `fromTo` màu viền/nhãn (0.4 s, `power2.out`), dòng sửa bằng `fromTo` opacity cho dải nền (0.4 s).
- Chỉ GSAP `fromTo`, không shader WebGL.
- Ra: fade-through/match-cut sang cảnh kế ở tầng dựng.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX ở hai cắt liền nhau (spec §5.4).

## SFX points
- Có thể một `buzz` rất nhẹ khi hộp lỗi bật (~1.5 s) và một `ding` nhẹ khi thẻ sửa bật (~3.5 s); tối đa 1 SFX mỗi 4–5 s, không SFX ở hai cắt liền nhau.
- Không đặt whoosh ở cắt vào cảnh cùng chủ đề.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): không dùng cảnh này; thay bằng `analogy` hoặc một ví dụ đời thường không mã.
- `tech` (L1–L4): lỗi phải là thông báo thật từ mã đã chạy; mã sai và mã sửa ngắn, tối đa 7 dòng mỗi thẻ; nhãn trên màn hình bằng tiếng Việt, tên biến/hàm/thông báo lỗi giữ nguyên tiếng Anh.

## Source note
Bản 9:16 tự dựng bằng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380), theo dạng `code-diff` trong bảng danh mục; không chép mã nguồn registry. Màu cú pháp lấy từ VS Code Dark Modern (`dark_plus.json`) qua helper chung `_kit/syntax.js`; cảnh không có slot ngôn ngữ nên nhận Java (hoặc tự nhận Python/JavaScript từ nội dung, mặc định Java). Tệp demo: `video-engine/scenes/mistake/demo/Wrong.java`, `Fix.java` (đã biên dịch và chạy thử với OpenJDK 21).
