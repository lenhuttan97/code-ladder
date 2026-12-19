# Spec: `cta`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Kêu gọi hành động và giới thiệu bài học kế tiếp trong roadmap.

## Slots (from catalog)
- `cta.next_lesson` — `text`, bắt buộc, mẫu: `"Bài tiếp: Vòng lặp trong Java"`.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín, không có dải bên cạnh, rail, vòng tròn hay dải trang trí.
- Cột nội dung: `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` căn giữa; `y 0–240` và `1540–1920` chỉ nền.
- Nội dung chính trong cột, hai pha:
  - Pha kết: kicker `CODE-LADDER` (JetBrains Mono 34 px + sao SVG accent), lời chào EB Garamond 140 px màu text, đường kẻ accent và dòng phụ JetBrains Mono 34 px.
  - Pha bài kế: kicker `BÀI KẾ TIẾP`, thẻ `card` chiếm phần lớn khung chứa tên bài EB Garamond 90 px màu text, mũi tên SVG 88 px màu accent và nhãn kênh JetBrains Mono 34 px; không có chữ dưới 28 px.
- Frame 0 có lời chào và kicker; một điểm accent mỗi khung trên thứ đang nói tới; màu `warn` không dùng trong cảnh này.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang; lời chào bên trái, thẻ bài kế bên phải hoặc dưới; kicker góc trên trái; phụ đề dưới. Lề an toàn tối thiểu 80 px; chữ tối thiểu 28 px.

## Beats
Từ neo trong lời đọc → thay đổi hình. Cảnh 8 s:
- 0–0.9 s: lời chào hiện ở frame 0, nhích ngang nhẹ; ~1.2 s đường kẻ accent dài ra.
- ~2.8 s: fade-through từ lời chào sang thẻ bài kế tiếp; ~3.0 s thẻ trượt lên.
- ~5.2 s: mũi tên `slideIn` từ trái rồi nudge nhẹ ở ~5.8 s.
- ~5.9 s: nhãn kênh hiện.
Một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: lời chào ở frame 0; fade-through chuyển sang bài kế; thẻ trượt lên; mũi tên `slideIn`.
- Ra: kết video bằng fade-through/match-cut; chỉ GSAP `fromTo`, không shader WebGL.

## Default transition
Cùng chủ đề, cảnh kế (hoặc kết video): fade-through/match-cut, không SFX (spec §5.4).

## SFX points
- Không đặt whoosh ở cắt vào cảnh này; nếu cần, một `pop` nhẹ lúc thẻ bài kế hiện (~2.8 s) và giữ khoảng cách ≥ 4–5 s với SFX trước, không đặt ở hai cắt liền nhau.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): lời chào gần gũi, tên bài kế nói như lời mời; không mã.
- `tech` (L1–L4): nêu tên bài kế hoặc chủ đề kỹ thuật tiếp theo trong roadmap.

## Source note
Bản 9:16 tự dựng bằng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380), không chép item registry cũ.
