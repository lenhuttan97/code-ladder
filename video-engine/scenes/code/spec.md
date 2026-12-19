# Spec: `code`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Cho người xem đọc một đoạn mã thật của bài học, hiện theo trang và tô sáng đúng dòng đang được nhắc tới.

## Slots (from catalog)
- `code.file` — `path`, bắt buộc, đường dẫn tệp mã nguồn repo-relative, mẫu: `"video-engine/scenes/code/demo/BytecodeDemo.java"` (bản demo 30 dòng). Bộ dựng đọc tệp và truyền nội dung vào biến `code-file`; có thể truyền thẳng văn bản mã nhiều dòng.
- `code.highlight` — `ranges`, bắt buộc, chuỗi khoảng dòng `"3-5,9"`, mẫu: `"3,8-9,19-20,25-26"`. Nhiều khoảng cách nhau bằng dấu phẩy; khoảng `a-b` giữ trên cùng một trang.
- `code.lang` — `enum`, bắt buộc, một trong `java`, `python`, `javascript`, `sql`, `bash`; mẫu: `"java"`. Hiển thị nhãn ngôn ngữ in hoa ở đầu cảnh (`JAVA`, `PYTHON`, `JS`, `SQL`, `BASH`).
- `code.output` — `text`, không bắt buộc, stdout thực của chương trình sau khi chạy mã (mỗi dòng một dòng in ra), mẫu cho `BytecodeDemo.java`: `"tong: 15\nx+y: 42\nOS: Linux\nJava: 21.0.13.1\nChay JVM!\nXong!"`. Bộ dựng lấy từ lần chạy thật, không bịa; có thể truyền chuỗi nhiều dòng. Để trống thì không có panel kết quả và thẻ mã giữ nguyên bố cục cũ (tối đa 15 dòng mỗi trang).

Được phép truyền `code.highlight` dưới dạng mảng JSON chuỗi (ví dụ `"[3,4]"`) hoặc chuỗi khoảng; cả hai được đọc thành danh sách dòng.

## Layout 9:16 (TikTok, 1080×1920)
- Vùng an toàn: y 288–1248, x 120–888, x tối đa 780 bên dưới y 840. Bố cục của kênh dùng chung: nội dung `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520`.
- Nền tràn khung 1080×1920 màu `night` (`#0F1B2D`); không dải trang trí, không vòng tròn, không dải đen.
- Cột nội dung `x 120–960`, `y 240–1380`:
  - Hàng đầu: kicker `MÃ NGUỒN` (JetBrains Mono 38 px + sao SVG accent) bên trái; bên phải là nhãn ngôn ngữ và số trang `TRANG 1/2` (JetBrains Mono 28 px, màu `muted`). Chữ trong hàng đầu giữ `x ≤ 888` (chừa lề phải 72 px).
  - Thẻ mã chiếm phần còn lại của cột (cao ~1080 px, rộng 840 px): nền `code` (`#0A1422`), viền 4 px `rgba(147, 166, 194, 0.55)`, bo góc 18 px.
  - Bên trong thẻ: JetBrains Mono **30 px**, line-height 64–66 px, mã tô màu cú pháp theo bảng “Màu cú pháp trong khối code” của `docs/video-style.md` (chữ thường/dấu câu `#D4D4D4`, keyword `#569CD6`, control `#C586C0`, string `#CE9178`, number `#B5CEA8`, function `#DCDCAA`, type `#4EC9B0`, variable `#9CDCFE`, constant `#4FC1FF`, comment `#6A9955`), số dòng 28 px màu `muted` cột rộng 34 px; **tối đa 39 ký tự mỗi dòng** để chữ không vượt `x ≤ 888`; không rút cỡ chữ dưới 28 px. Dùng helper chung `_kit/syntax.js` (escape HTML trước khi tạo span).
  - Khi có `code.output`: dưới thẻ mã là panel kết quả (cách 18 px) nền `code` (`#0A1422`), viền 4 px `rgba(147,166,194,0.35)`, bo góc 18 px, padding 20 px trên/dưới, 28 px trái, 96 px phải để chữ vẫn `x ≤ 888`. Nhãn `KẾT QUẢ` (JetBrains Mono 500 28 px, màu `muted`, in hoa, giãn chữ 0.12em) trên cùng; từng dòng stdout là JetBrains Mono 500 **28 px**, line-height 40 px, màu `text`, xuống dòng tự nhiên khi dài. Panel cao theo số dòng (88 px + 40 px mỗi dòng, tối đa 12 dòng), chiếm chỗ cố định dưới thẻ mã; thẻ mã co lại và số dòng tối đa mỗi trang được tính lại cho vừa thẻ (ví dụ stdout 6 dòng → panel 328 px, thẻ còn 736 px → 10 dòng/trang; công thức `floor((1082 − 18 − panel − 60) / 66)`, kẹp trong 6–15). Panel kết quả có sẵn từ frame 0 và giữ nguyên suốt cảnh.
  - Trang có nhiều hơn số dòng tối đa mỗi trang thì tách trang theo khoảng tô sáng: cắt trước dòng đầu của khoảng tô sáng nếu khoảng đó vắt qua ranh giới trang (trừ khi khoảng dài hơn số dòng tối đa).
  - Dòng đang nói tới giữ nguyên màu cú pháp: nó có dải nền `card-strong` (`#1E3350`) và vạch accent `#4FC3F7` 6 px ở lề trái (vạch là accent của khung, không tô lại chữ); số dòng vẫn màu `muted`. Không quá một khoảng tô sáng mỗi nhịp.
- Frame 0 có sẵn thẻ mã, trang chứa khoảng tô sáng đầu tiên và panel kết quả (nếu có), không trống.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn trên màn hình.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang: kicker trái trên, thẻ mã chiếm phần lớn khung, danh sách số dòng; tối đa 15 dòng mỗi trang, JetBrains Mono ≥ 28 px; số trang bên phải; phụ đề dưới. Lề an toàn tối thiểu 80 px.

## Beats
Từ neo trong lời đọc → đổi trang hoặc chuyển khoảng tô sáng. Cảnh 8 s, ví dụ với tệp 30 dòng và 2 trang:
- 0 s: trang 1, tô sáng khoảng đầu tiên (mẫu: dòng 3).
- ~1.5 s: đổi khoảng tô sáng sang khoảng kế trên cùng trang (mẫu: dòng 8–9).
- ~3.5 s: sang trang kế, tô sáng khoảng đầu của trang đó (mẫu: dòng 19–20).
- ~5.5 s: đổi khoảng tô sáng trên trang mới (mẫu: dòng 25–26).
Nếu chỉ có một khoảng tô sáng, nhịp luân phiên bật/tắt tô sáng. Nếu tệp ngắn hơn số dòng tối đa mỗi trang, mọi nhịp chỉ chuyển khoảng tô sáng, không giảm cỡ chữ. Với stdout 6 dòng của `BytecodeDemo.java`, `code.output` làm mỗi trang còn 10 dòng nên tệp 30 dòng thành 3 trang; bốn nhịp vẫn phủ bốn khoảng tô sáng. Không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: trang đầu, vùng tô sáng đầu và panel kết quả (nếu có) có sẵn ở frame 0; đổi nhịp bằng bật/tắt dải nền `card-strong` + vạch accent của dòng (`fromTo` opacity, 0.35 s) và chuyển trang bằng giao mờ (`fromTo` opacity, 0.25 s).
- Chỉ GSAP `fromTo`, không shader WebGL.
- Ra: fade-through/match-cut sang cảnh kế ở tầng dựng.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX ở hai cắt liền nhau (spec §5.4).

## SFX points
Có thể một `typing` rất nhẹ hoặc `pop` khi đổi trang (~3.5 s); tối đa 1 SFX mỗi 4–5 s; không đặt whoosh ở cắt vào cảnh cùng chủ đề.

## Duration
TikTok 6–12 s (mẫu 8 s); tệp dài hơn thì tách trang hoặc tách cảnh; YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): không dùng cảnh này; thay bằng `analogy`.
- `tech` (L1–L4): đoạn mã thật, ngắn, chạy được; chọn khoảng tô sáng đúng dòng được nhắc tới; chú thích trên màn hình bằng tiếng Việt, tên biến/hàm giữ tiếng Anh.

## Source note
Bản 9:16 tự dựng bằng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380), tham khảo ý tưởng `code-typing` (chỉ có bản 16:9 trong registry); không chép mã nguồn registry. Màu cú pháp lấy từ VS Code Dark Modern (`dark_plus.json`) qua helper chung `_kit/syntax.js`; ngôn ngữ lấy từ slot `code.lang` (`java`, `python`, `javascript`; `sql`/`bash` chưa có tokenizer nên hiện màu chữ mặc định). Tệp demo 30 dòng: `video-engine/scenes/code/demo/BytecodeDemo.java`. Panel `code.output` lấy stdout thật của `java BytecodeDemo` (6 dòng, chạy bằng JDK 21.0.13.1 trên Linux), không thêm chữ nào ngoài stdout.
