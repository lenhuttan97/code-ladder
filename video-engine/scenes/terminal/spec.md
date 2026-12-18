# Spec: `terminal`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Mô phỏng một phiên dòng lệnh thật: lệnh được gõ (typing reveal) rồi stdout thực của chương trình hiện ra dưới dạng văn bản. Cảnh chia hai phần trên cột dọc: panel trên là mã nguồn thực (mã Java được tô màu cú pháp qua `_kit/syntax.js`: `HFSyntax.highlight(code, "java")`), panel dưới là terminal chạy lệnh và in kết quả thực. Dùng để chạy một ví dụ code thật và hiển thị kết quả chạy.

## Slots (from catalog)
- `terminal.command` — `text`, bắt buộc, lệnh được gõ vào terminal, mẫu: `"javac Hello.java && java Hello"`.
- `terminal.stdout` — `text`, không bắt buộc, stdout thực của chương trình (mỗi dòng một lệnh `System.out.println` / `print`), mẫu: `"Xin chào các bạn\nĐây là chương trình đầu tiên"`.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920 màu `night` (`#0F1B2D`); không dải trang trí.
- Cột nội dung `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` để trống.
- Kicker `CHẠY THỬ` (JetBrains Mono 38 px + sao SVG accent) ở góc trên trái, ngoài thẻ, như cảnh `code`.
- Thẻ trên (mã nguồn thực `demo/Hello.java`, giữ xuống dòng): nền `code` (`#0A1422`), viền 4 px `rgba(147,166,194,0.55)`, bo 18 px, nhãn `Hello.java` 28 px muted, mã JetBrains Mono 28 px, line-height 62 px, tô màu qua `_kit/syntax.js` (`HFSyntax.highlight(line, "java")`, bảng màu cú pháp trong `docs/video-style.md`). Dòng dài (lệnh `println` + chuỗi) được xuống dòng trong chính mã nguồn để không vượt `x ≤ 888`.
- Thẻ dưới (terminal): cùng nền/viền, nhãn `terminal` 28 px muted; mỗi lệnh là một dòng prompt `$ ` + lệnh, JetBrains Mono 40 px, tự xuống dòng (`pre-wrap`, `break-all`), không cắt. Lệnh tách theo `&&` thành các prompt riêng (`javac Hello.java`, rồi `java Hello`). Stdout 40 px màu text bên dưới.
- Hai thẻ co theo nội dung, cùng kicker lấp cột y 240–1380; không có vùng trống lớn.
- Một accent mỗi khung: `$` của dòng đang gõ (dòng trước đó đổi sang muted); con trỏ màu text. Không dùng `warn`.
- Frame 0 có kicker, thẻ mã đầy đủ và prompt đầu tiên.
- Phụ đề: 3–5 từ, từ đang đọc màu accent, nằm ngoài cảnh.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang: kicker góc trên trái, panel trên (mã nguồn) và panel dưới (terminal) xếp trên/dưới hoặc trái/phải tùy không gian, prompt và lệnh xuống dòng tự nhiên nếu dài; phụ đề dưới. Lề an toàn tối thiểu 80 px.

## Beats
Cảnh 8 s, lệnh `javac Hello.java && java Hello`:
- 0 s: kicker, mã nguồn, prompt 1 có sẵn.
- ~0.55–1.7 s: gõ `javac Hello.java`.
- ~2.6–3.4 s: prompt 2, gõ `java Hello`.
- ~4.0 s và ~4.6 s: hai dòng stdout hiện mờ dần (0.4 s).
Không đứng yên quá 3 s.

## In/Out motion
- Gõ chữ: GSAP `fromTo` trên bộ đếm ký tự (seekable); stdout `fromTo` opacity 0.4 s. Không shader.
- Ra: fade-through/match-cut ở tầng dựng.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX ở hai cắt liền nhau (spec §5.4).

## SFX points
Một `typing` rất nhẹ khi lệnh đang gõ, một `pop` khi stdout hiện (~3.0 s); tối đa 1 SFX mỗi 4–5 s; không đặt whoosh ở cắt vào cảnh cùng chủ đề.

## Duration
TikTok 6–12 s (mẫu 8 s); stdout nhiều dòng thì kéo dài hoặc tách cảnh; YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): lệnh đơn giản, stdout dễ hiểu, không thuật ngữ.
- `tech` (L1–L4): lệnh thật, stdout thật (chạy chương trình trong `code/` và paste kết quả thực), chú thích bằng tiếng Việt, tên lệnh/biến giữ tiếng Anh.

## Source note
Bản 9:16 tự dựng bằng HTML/CSS + GSAP, token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380). Mã nguồn được tô màu bằng `_kit/syntax.js` (`HFSyntax.highlight(code, "java")`), stdout là kết quả thực của chạy chương trình (ví dụ `javac Hello.java && java Hello` → "Xin chào các bạn\nĐây là chương trình đầu tiên"), không bịa số. Mã nguồn hiển thị là `demo/Hello.java` (nhúng cố định trong cảnh, không phải slot); stdout mặc định là đầu ra thật của `javac` + `java` trên tệp đó.
