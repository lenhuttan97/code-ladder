# Spec: `analogy`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Ví dụ đời thường cho một khái niệm trừu tượng: 1–3 minh hoạ đơn giản hiện dần dưới một nhãn ngắn, để người xem nắm ý trước khi gặp thuật ngữ hoặc mã.

## Slots (from catalog)
- `analogy.illustration` — `asset[]` (truyền dưới dạng chuỗi JSON), bắt buộc, 1–3 phần tử; mỗi phần tử là id thư viện, đường dẫn `.svg`, hoặc markup `<svg>…</svg>` nội tuyến. Mẫu demo dùng SVG nội tuyến dựng sẵn trong template (không dùng ảnh mạng).
- `analogy.label` — `text`, không bắt buộc, mẫu: `"Biến như hộp dán nhãn"`.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín, không có dải bên cạnh, rail, vòng tròn hay dải trang trí.
- Cột nội dung: `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` căn giữa; `y 0–240` và `1540–1920` chỉ nền.
- Nội dung chính trong cột: kicker từ slot `analogy.kicker` (mặc định `Ví dụ`, hiển thị in hoa; JetBrains Mono 34 px + sao SVG accent), nhãn EB Garamond 120 px (tối đa 2 dòng), đường kẻ accent, rồi 1–3 minh hoạ. Lúc này chỉ hiển thị **một** minh hoạhero (inline SVG, không gọi mạng) cao >= 480 px, đặt trong thẻ `card` (`#17283F`) viền hairline bo góc 16 px; không có chữ dưới 28 px.
- Frame 0 có kicker, nhãn và minh hoạ đầu tiên (không trống); một điểm accent mỗi khung trên thứ đang nói tới (viền minh hoạ flash accent, đường kẻ accent); màu `warn` không dùng trong cảnh này.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang: nhãn lớn bên trái, 1–3 minh hoạ xếp ngang bên phải hoặc dải dưới; kicker góc trên trái; phụ đề dưới. Lề an toàn tối thiểu 80 px; chữ tối thiểu 28 px.

## Beats
Từ neo trong lời đọc → minh hoạ/nhãn thay đổi. Cảnh 8 s với 1 minh hoạhero:
- 0 s: kicker, nhãn và minh hoạhero có sẵn ở frame 0.
- ~4.8 s: nhấn minh hoạhero (viền đổi sang accent).
- ~5.9 s: đường kẻ accent dưới nhãn vẽ ra 340 px.
Nếu có 2–3 minh hoạ, các minh hoạ sau trượt vào cách nhau >= 3 s; vẫn có thay đổi sau mỗi mốc 3–5 s. Một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: minh hoạhero và nhãn ở frame 0; minh hoạhero mở rộng mờ dần; nhấn minh hoạ bằng `fromTo` màu viền; đường kẻ vẽ từ 0 ra 340 px.
- Chỉ GSAP `fromTo`, không dùng `from`, không shader WebGL.
- Ra: fade-through/match-cut sang cảnh kế ở tầng dựng.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX (spec §5.4).

## SFX points
- Có thể một `pop` nhẹ khi nhấn minh hoạ (~4.8 s), không đặt quá 1 SFX mỗi 4–5 s và không SFX ở hai cắt liền nhau.
- Không đặt whoosh ở cắt vào cảnh cùng chủ đề.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): đây là cảnh chính thay cho `code`/`terminal`/`mistake`; ví dụ gần gũi, minh hoạ ẩn dụ rõ, nhãn đời thường.
- `tech` (L1–L4): dùng ví dụ để mở khái niệm trừu tượng rồi mới chuyển sang sơ đồ hoặc mã; nhãn nêu đúng ẩn dụ, tránh dùng từ kỹ thuật chưa giải thích.

## Source note
Tự dựng HTML + SVG nội tuyến + GSAP; không dùng ảnh mạng. Minh hoạhero >= 480 px, inline SVG, bản 9:16 dùng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380).

## Lời dẫn của kicker

Không dùng từ "ví von". Kicker là một cụm từ giảng dạy đời thường, không cố định, chọn theo lời thoại của beat: "Ví dụ", "Giống như là", "Có thể hiểu là", "Tương tự như"… Đặt qua slot `analogy.kicker` trong storyboard; để trống thì dùng "Ví dụ".
