# Spec: `stat`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Hiển thị một con số lớn kèm đơn vị và một biểu đồ cột nhỏ để người xem nắm được thang giá trị của một chỉ số.

## Slots (from catalog)
- `stat.number` — `number`, bắt buộc, con số chính, mẫu: `85`; số lớn được rút gọn kiểu Việt Nam (`3000000000` → `3 tỷ`, `1500000` → `1,5 triệu`, `15000` → `15.000`), dấu thập phân là dấu phẩy.
- `stat.unit` — `text`, không bắt buộc, đơn vị của con số, mẫu: `"%"`; để trống thì không hiện đơn vị.
- `stat.data` — `json`, không bắt buộc, mảng object `{ "label": string, "value": number }` cho biểu đồ cột nhỏ (tối đa 4 cột; cột thứ 5 trở đi bị bỏ), mẫu: `[{"label":"Java","value":85},{"label":"Python","value":72},{"label":"Node.js","value":61}]`. Không có dữ liệu hợp lệ thì ẩn biểu đồ và cho con số chiếm phần còn lại của cột.

## Source line
- `stat.source` — `text`, không bắt buộc, dòng nguồn nhỏ dưới biểu đồ (slot mở rộng của template, ngoài 3 slot lõi của catalog), mẫu: `"dữ liệu mẫu — chỉ dùng làm demo"`. Luôn lấy từ slot, không viết cứng số liệu vào template. Nếu dữ liệu chưa có nguồn thật thì dòng này phải ghi rõ là dữ liệu mẫu.

## Layout 9:16 (TikTok, 1080×1920)
- Vùng an toàn: y 288–1248, x 120–888, x tối đa 780 bên dưới y 840. Bố cục của kênh dùng chung: nội dung `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` căn giữa; `y 0–240` và `1540–1920` chỉ nền.
- Nền tràn khung 1080×1920 màu `night` (`#0F1B2D`); không dải trang trí, không vòng tròn, không thẻ sáng.
- Cột nội dung `x 120–960`, `y 240–1380`, lề phải 72 px để mọi chữ nằm trong `x ≤ 888`:
  - Hàng đầu: kicker `CHỈ SỐ` (JetBrains Mono 38 px màu `muted`, sao SVG accent) ở góc trên trái, cao 38 px.
  - Khối số lớn: con số EB Garamond 400, cỡ tối đa 220 px (tự thu về 184/154/124/98 px khi chuỗi dài), màu accent `#4FC3F7` lúc đầu; đơn vị JetBrains Mono 600 64 px màu `muted` đặt cùng dòng baseline bên phải con số. Khối cao tối thiểu 200 px.
  - Thẻ biểu đồ chiếm phần còn lại của cột (khoảng 790 px): nền `card` (`#17283F`), viền 4 px `rgba(147,166,194,0.35)`, bo góc 18 px, bóng mờ nhẹ; padding trong 26 px trên, 28 px hai bên, 20 px dưới.
  - Trong thẻ: vùng vẽ và hàng nhãn. Vùng vẽ có một đường cơ sở chung (baseline) 3 px màu `muted` mờ chạy ngang đáy, chừa 54 px phía trên cho nhãn giá trị. Mỗi cột là một khối chữ nhật rộng tối đa 170 px, bo góc trên 12 px, mọc từ đúng baseline (đáy cột trùng baseline); giá trị + đơn vị (JetBrains Mono 600 **30 px**, màu `text`, ví dụ `85%`; đơn vị không phải `%` cách một dấu cách) nằm TRÊN đỉnh cột; nhãn cột (JetBrains Mono 500 **30 px**, màu `muted`) nằm DƯỚI baseline, canh giữa theo cột, cao 56 px, cắt bằng dấu ba chấm nếu quá dài.
  - Màu cột: các cột mặc định màu `muted` (`#93A6C2`). Ở nhịp cuối, cột cao nhất (cột đầu tiên nếu bằng nhau) chuyển sang accent `#4FC3F7` và nhãn của nó sang `text`; cùng lúc con số lớn chuyển từ accent về `text`. Vì vậy mỗi khung chỉ có một điểm accent nội dung (ngoài sao kicker dùng chung): ban đầu là con số lớn, về cuối là cột cao nhất.
  - Dòng nguồn (JetBrains Mono 500 **28 px**, màu `muted`, line-height 1.35) nằm dưới thẻ biểu đồ, canh trái, tối đa 768 px.
- Không chữ dưới 28 px.
- Frame 0 có kicker, thẻ biểu đồ, baseline và hàng nhãn cột (không trống); con số và đơn vị đã hiện dần từ ~0.15 s.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn trên màn hình.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang: kicker góc trên trái, con số lớn + đơn vị bên trái, thẻ biểu đồ cột bên phải với cùng baseline/nhãn/giá trị, dòng nguồn dưới; phụ đề dưới. Lề an toàn tối thiểu 80 px; chữ tối thiểu 28 px.

## Beats
Từ neo trong lời đọc → con số đơn vị hiện / cột biểu đồ mọc dần. Cảnh 8 s, ví dụ số 85%:
- 0 s: kicker, thẻ biểu đồ, baseline và nhãn cột có sẵn ở frame 0; con số, đơn vị, giá trị cột và dòng nguồn còn ẩn; cột cao 0.
- ~0.15 s: con số lớn hiện mờ dần và trượt lên 24 px (0.45 s); là accent lúc này.
- ~0.8 s: đơn vị hiện mờ dần (0.35 s).
- ~1.4–2.8 s: từng cột mọc từ baseline lên đúng tỉ lệ giá trị (0.5 s mỗi cột, cách 0.3 s); giá trị + đơn vị trên đỉnh cột hiện theo cột.
- ~3.4 s: dòng nguồn hiện mờ dần.
- ~4.6 s: cột cao nhất chuyển sang accent, nhãn cột đó sang `text`, con số lớn chuyển về `text` (0.4 s); xong trước 5.0 s.
Không đứng yên quá 3 s (TikTok): các nhịp đổi màu/hiện hình cách nhau dưới 3 s.

## In/Out motion
- Vào: khung, baseline và nhãn có sẵn ở frame 0; con số và đơn vị bằng `fromTo` opacity (+ `y` cho con số); cột mọc bằng `fromTo` chiều cao CSS từ `0%` lên tỉ lệ giá trị; giá trị và dòng nguồn bằng `fromTo` opacity; nhấn cột cao nhất bằng `fromTo` màu (con số, cột, nhãn). Tất cả dùng `immediateRender: false`.
- Chỉ GSAP `fromTo` (thuộc tính hình học/màu của phần tử HTML), không SVG transform, không shader WebGL.
- Ra: fade-through/match-cut sang cảnh kế ở tầng dựng.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX ở hai cắt liền nhau (spec §5.4).

## SFX points
Một `pop` nhẹ khi con số lớn hiện (~0.15 s), một `pop` nhẹ khi nhóm cột bắt đầu mọc (~1.4 s); tối đa 1 SFX mỗi 4–5 s; không đặt whoosh ở cắt vào cảnh cùng chủ đề.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): con số sống thực (ví dụ số người dùng một app quen thuộc), đơn vị đơn giản.
- `tech` (L1–L4): con số kỹ thuật thật (hiệu năng, bộ nhớ, số lượng request), đơn vị có nghĩa, chú thích bằng tiếng Việt.

## Source note
Bản 9:16 tự dựng bằng HTML/CSS + GSAP trên kit code-ladder (màu "night", cột x 120–960, y 240–1380), không dùng registry item. Con số, đơn vị và dữ liệu phải khớp `lesson.md` và nguồn của nó, không bịa số: nếu chưa có số thật, ghi rõ "dữ liệu mẫu — chỉ dùng làm demo" trong `stat.source`. Bản gallery dùng dữ liệu mẫu `85%` với ba cột `Java 85`, `Python 72`, `Node.js 61` và dòng nguồn "dữ liệu mẫu — chỉ dùng làm demo"; không tuyên bố đây là số liệu thật. Phụ đề không nằm trong cảnh này (tầng dựng lo, vùng y 1400–1520).
