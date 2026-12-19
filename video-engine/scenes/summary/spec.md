# Spec: `summary`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Gom 3–5 ý chính đã nói thành các khối xếp dần, để người xem chốt lại bài học.

## Slots (from catalog)
- `summary.points` — `json`, bắt buộc, mảng 3–5 chuỗi; mẫu: `["JVM chạy bytecode","Viết một lần, chạy mọi nơi","Bộ nhớ được quản lý tự động","Hiểu JVM để tối ưu hiệu năng"]`.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín, không có dải bên cạnh, rail, số trang trí hay dải trang trí.
- Cột nội dung: `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` căn giữa; `y 0–240` và `1540–1920` chỉ nền.
- Nội dung chính trong cột: kicker `TÓM TẮT` (JetBrains Mono 34 px + sao SVG accent), rồi 3–5 khối xếp dọc chia đều chiều cao cột (mỗi khối >= 1 row, cùng rộng 840 px). Mỗi khối nền `card` (`#17283F`), viền hairline, bo góc 12 px; số thứ tự JetBrains Mono 44 px bên trái, chữ Inter 40 px bên phải; không có chữ dưới 28 px.
- Khối đầu hiện ngay ở frame 0; các khối sau trượt lên nhẹ; khối đầu nhấn viền accent ở nhịp chốt.
- Một điểm accent mỗi khung trên thứ đang nói tới (khối đang nhấn); màu `warn` không dùng trong cảnh này.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang; kicker trái trên, các khối xếp 1–2 cột hoặc dòng thời gian dọc ở giữa; mỗi khối hiện theo từ neo; phụ đề dưới. Lề an toàn tối thiểu 80 px; chữ tối thiểu 28 px.

## Beats
Từ neo trong lời đọc → khối tương ứng hiện ra. Cảnh 8 s với 4 ý: ý 1 ở frame 0; ý 2 ~1.4 s; ý 3 ~2.8 s; ý 4 ~4.2 s; ~5.7 s nhấn khối 1 (nền `card-strong`, viền accent); ~6.7 s kicker nhấn nhẹ. Một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: khối đầu có sẵn ở frame 0; các khối sau `fromTo` từ dưới lên; nhấn khối chốt bằng `fromTo` màu nền/viền.
- Ra: fade-through/match-cut sang cảnh kế; chỉ GSAP `fromTo`, không shader WebGL.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX (spec §5.4).

## SFX points
- Tối đa một `pop` nhẹ khi khối chốt được nhấn (~5.7 s); không đặt quá 1 SFX mỗi 4–5 s và không SFX ở hai cắt liền nhau.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s. Nhiều hơn 5 ý thì tách cảnh hoặc tóm tắt lại.

## beginner vs tech
- `beginner` (L0): 3 ý ngắn, lời đời thường, không mã.
- `tech` (L1–L4): 3–5 ý có thuật ngữ chính xác, có thể nhắc đánh đổi hoặc con số đã nói trong bài.

## Source note
Tự dựng HTML + GSAP; bản 9:16 dùng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380), không chép item registry cũ.
