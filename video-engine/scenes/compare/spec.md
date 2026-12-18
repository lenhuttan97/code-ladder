# Spec: `compare`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
So sánh hai khái niệm, hai công nghệ hoặc hai trạng thái để người xem thấy khác biệt ngay: mỗi bên một thẻ có tên, nội dung thật (mã chạy được hoặc 2–4 ý ngắn) và biểu tượng, cuối cảnh chốt một dòng "dùng X khi…, dùng Y khi…".

## Slots (from catalog)
- `compare.left` — `text`, bắt buộc, nhiều dòng: dòng đầu là tên bên trên (mẫu: `"Java"`), các dòng sau tối đa 6 dòng ngắn là mã thật hoặc 2–4 ý ngắn (mẫu: đoạn Hello World 4 dòng).
- `compare.right` — `text`, bắt buộc, nhiều dòng: dòng đầu là tên bên dưới (mẫu: `"Python"`), các dòng sau tối đa 6 dòng ngắn (mẫu: đoạn Hello World 5 dòng).
- `compare.icon_left` — `asset`, không bắt buộc, id thư viện hoặc đường dẫn ảnh hoặc markup `<svg>…</svg>`; mẫu: `"icon__tech__java__v1"` (id dựng sẵn trong template: `icon__tech__java__v1`, `icon__tech__python__v1`, `icon__tech__nodejs__v1`). Để trống thì không hiện ô icon.
- `compare.icon_right` — `asset`, không bắt buộc; mẫu: `"icon__tech__python__v1"`.
- `compare.verdict` — `text`, không bắt buộc, một dòng chốt "dùng X khi…, dùng Y khi…" ở cuối vùng nội dung, hiện sau cùng (mẫu: `"Dùng Java khi cần kiểu chặt, dùng Python khi cần viết nhanh"`). Để trống thì bỏ ô này và hai thẻ cao thêm.

## Layout 9:16 (TikTok, 1080×1920)
- Vùng an toàn: y 288–1248, x 120–888, x tối đa 780 bên dưới y 840. Bố cục của kênh dùng chung: nội dung `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520`.
- Nền tràn khung 1080×1920 màu `night` (`#0F1B2D`); không dải trang trí, không vòng tròn, không dải đen.
- Cột nội dung `x 120–960`, `y 240–1380`:
  - Hàng đầu: kicker `SO SÁNH` (JetBrains Mono 38 px + sao SVG accent), chữ giữ `x ≤ 888`.
  - Hai thẻ xếp trên/dưới, mỗi thẻ cao ~451 px, rộng 840 px: nền `card` (`#17283F`), viền 4 px, bo góc 18 px, phần chữ lề phải 68 px để giữ `x ≤ 888`.
  - Trong mỗi thẻ: hàng đầu cao 72 px gồm số thứ tự `01`/`02` (JetBrains Mono 30 px) bên trái và ô icon 72×72 px bên phải. Icon lấy từ thư viện hoặc SVG nội tuyến, **cùng một cách tô** ở cả hai bên: đơn sắc trắng bằng `filter: grayscale(1) brightness(0) invert(1)`, opacity 1, không bên nào mờ hơn bên nào; không có icon thì bỏ trống ô.
  - Phần nội dung thẻ căn giữa theo chiều dọc: tên (dòng đầu của `left`/`right`) dùng EB Garamond 400, line-height 1.25, tự chọn cỡ lớn nhất trong dải 36–88 px cho vừa chiều rộng và chiều cao còn lại (tên ngắn đạt 88 px); dưới tên là tối đa 6 dòng nội dung.
  - Nội dung dạng mã (có `{ } = ;`, từ khoá như `def`, `class`, `public`, `print`…) dùng JetBrains Mono 500 **30 px**, line-height 40 px, giữ khoảng trắng đầu dòng, tối đa 39 ký tự mỗi dòng, tô màu cú pháp theo bảng “Màu cú pháp trong khối code” của `docs/video-style.md` qua helper chung `_kit/syntax.js`. Ngôn ngữ lấy từ dòng tên đầu tiên của `left`/`right` (`Java`, `Python`, `JavaScript`/`Node.js`), nếu không nhận ra thì đoán theo nội dung, mặc định `java`. Nội dung dạng ý ngắn dùng Inter 500 34 px, line-height 1.35, tối đa 4 ý, màu `text` (`#E8EEF7`).
  - Giữa hai thẻ là nhãn `SO VỚI` (JetBrains Mono 32 px màu `muted`, căn giữa, cao 40 px, cách hai thẻ 12 px).
  - Cuối vùng nội dung là dòng `compare.verdict` (Inter 600, **44 px**, line-height 1.22, tối đa 2 dòng, lề phải 72 px để chữ ≤ 888), sát đáy vùng `y 240–1380`.
  - Màu trạng thái: thẻ đang bật có viền, số thứ tự và tên màu accent `#4FC3F7`; thẻ còn lại viền `muted` `rgba(147,166,194,0.55)`, tên `text` `#E8EEF7`, số thứ tự `muted`; icon hai bên giống nhau. Mỗi khung chỉ một thẻ bật (một điểm accent, ngoài sao kicker dùng chung như các cảnh khác).
- Frame 0 có cả hai thẻ, tên, nội dung, icon và nhãn `SO VỚI`; thẻ trên đang bật accent; dòng chốt ẩn (sẽ hiện ở nhịp cuối); không trống.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn trên màn hình.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang hai cột trái/phải theo `comparison-split`: mỗi cột một thẻ có tên, nội dung thật (mã JetBrains Mono ≥ 28 px hoặc 2–4 ý) và icon cùng cách tô; nhãn `SO VỚI` giữa hai cột; dòng `verdict` chạy dưới hai cột; kicker góc trên trái; chữ tối thiểu 28 px; phụ đề dưới.

## Beats
Từ neo trong lời đọc → đổi thẻ đang nhấn, cuối cùng hiện dòng chốt. Cảnh 8 s:
- 0 s: thẻ trên bật accent (viền, số thứ tự, tên); thẻ dưới để `muted`/`text`; dòng chốt ẩn.
- ~1.5 s: tên và số thứ tự thẻ trên về `text`/`muted`, chỉ còn viền accent; thẻ dưới vẫn chờ.
- ~3.5 s: thẻ trên tắt accent (viền về `muted`); thẻ dưới bật accent (viền, số thứ tự, tên); icon hai bên không đổi opacity.
- ~5.5 s: tên và số thứ tự thẻ dưới về `text`/`muted`, chỉ còn viền accent; dòng `verdict` hiện dần (opacity 0 → 1) và là nội dung cuối cùng được hiện.
Không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: hai thẻ và nội dung có sẵn ở frame 0; nhịp đổi trạng thái bằng `fromTo` màu viền/chữ (0.4 s, `power2.out`), dòng chốt bằng `fromTo` opacity (0.4 s).
- Chỉ GSAP `fromTo`, không shader WebGL.
- Ra: fade-through/match-cut sang cảnh kế ở tầng dựng.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX ở hai cắt liền nhau (spec §5.4).

## SFX points
- Có thể một `pop` nhẹ khi thẻ dưới bật (~3.5 s), cách SFX trước ≥ 4–5 s; không SFX ở hai cắt liền nhau.
- Không đặt whoosh ở cắt vào cảnh cùng chủ đề.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): tên đời thường, nội dung là 2–4 ý ngắn (không mã), icon minh hoạ giúp nhận ra hai bên; dòng chốt ngắn "dùng X khi…, dùng Y khi…".
- `tech` (L1–L4): tên công nghệ/khái niệm; nội dung là mã thật chạy được của cùng một việc (ví dụ Hello World) hoặc 2–4 ý trade-off; icon thư viện; dòng chốt nêu khi nào dùng bên nào.

## Source note
Bố cục lấy ý từ component `comparison-split` của registry HyperFrames (hai panel so sánh, một bên nhấn mạnh; xem cache registry `components/comparison-split.json`), tự dựng lại cho 9:16 xếp trên/dưới bằng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380), không cài thêm item registry; yêu cầu nội dung thật hai bên và dòng chốt "dùng X khi…, dùng Y khi…" theo `docs/video-style.md` mục "Phần so sánh X và Y". Màu cú pháp lấy từ VS Code Dark Modern (`dark_plus.json`) qua helper chung `_kit/syntax.js`; ngôn ngữ hai bên suy ra từ dòng tên (`Java`, `Python`, `JavaScript`). Icon dựng sẵn chép từ `video-engine/library/icons/tech/` (cùng đơn sắc hoá bằng CSS). Tệp demo đã chạy với OpenJDK 21 và Python 3: `video-engine/scenes/compare/demo/Hello.java`, `hello.py` (cùng in ra `Hello`).
