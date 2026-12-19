# Spec: `title`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Thẻ tiêu đề hoặc thẻ chương, giới thiệu chủ đề bài học ngay đầu video.

## Slots (from catalog)
- `title.kicker` — `text`, bắt buộc, mẫu: `"JAVA #001"`.
- `title.title` — `text`, bắt buộc, mẫu: `"Biến trong Java hoạt động thế nào?"`.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín, không có dải bên cạnh, rail, vòng tròn hay dải trang trí.
- Cột nội dung: `x 120–960`, `y 240–1380`, tâm `x 540`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` căn giữa; `y 0–240` và `1540–1920` chỉ nền.
- Khối tiêu đề chiếm >= 50% chiều cao cột (>= 570px): kicker `JAVA #001` (JetBrains Mono 34 px + sao SVG màu accent `#4FC3F7`), tiêu đề EB Garamond lớn, dòng phụ Inter 44 px; không có chữ dưới 28 px.
- Frame 0 đã có kicker và tiêu đề (không trống); nhịp sau vẽ đường kẻ accent, hiện dòng phụ, nhấn từ khóa accent.
- Một điểm accent mỗi khung trên thứ đang nói tới; màu `warn` không dùng trong cảnh này.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang; kicker trái trên (cùng ngôi sao san hô), tiêu đề EB Garamond lớn chiếm trái/giữa khung, nền cream, có thể thêm đường kẻ ink ngắn dưới tiêu đề; phụ đề dưới. Lề an toàn tối thiểu 80 px; không có chữ dưới 28 px.

## Beats
Từ neo trong lời đọc → thay đổi hình. Cảnh 8 s: frame 0 có khối + kicker + tiêu đề; ~0.7 s đường kẻ accent vẽ ra 320 px; ~1.3 s tiêu đề hiện lên; ~2.6 s dòng phụ hiện (từ khóa màu accent); ~5.0–5.5 s nhấn từ khóa tiêu đề bằng accent. Một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: kicker và tiêu đề hiện ngay ở frame 0; kicker trượt lên nhẹ; đường kẻ accent vẽ từ 0 ra 320 px; tiêu đề và dòng phụ trượt lên mờ dần.
- Ra: chuyển cảnh mềm sang cảnh kế (fade-through/match-cut) ở tầng dựng; không dùng `from`, chỉ GSAP `fromTo`, không shader WebGL.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX (spec §5.4).

## SFX points
- Không bắt buộc; nếu dùng, tối đa một `pop` nhẹ lúc dòng phụ xuất hiện (~2.6 s), không đặt ở cắt cảnh liền trước/sau.
- Tối đa 1 SFX mỗi 4–5 s; whoosh (nếu đổi phần) dài 400–500 ms, đỉnh đúng khung cắt.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s. Dài hơn thì tách cảnh.

## beginner vs tech
- `beginner` (L0): tiêu đề ngắn, lời nói đời thường; không cần mã hay thuật ngữ.
- `tech` (L1–L4): tiêu đề nêu khái niệm kỹ thuật cụ thể; kicker ghi số bài/track.

## Source note
Bản 9:16 tự dựng bằng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380), không chép item registry cũ.
