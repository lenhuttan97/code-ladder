# Spec: `diagram`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Sơ đồ dựng dần: các khối dữ liệu thật hiện theo thứ tự, mũi tên được vẽ ra và một chấm dữ liệu chạy dọc mỗi cạnh để người xem thấy luồng đi qua từng bước.

## Slots (from catalog)
- `diagram.nodes` — `json`, bắt buộc, mảng object `{ "id": string, "label": string, "icon"?: string }`, tối đa 8 khối (9:16 khuyến nghị 3–6 khối). Mẫu: `[{"id":"hello","label":"Hello.java"},{"id":"javac","label":"javac"},{"id":"bytecode","label":"Bytecode (.class)"},{"id":"jvm","label":"JVM"},{"id":"win","label":"Windows"},{"id":"mac","label":"macOS"},{"id":"linux","label":"Linux"}]`.
- `diagram.edges` — `json`, không bắt buộc, mảng object `{ "from": id, "to": id, "label"?: string }`. Mẫu: `[{"from":"hello","to":"javac","label":"biên dịch"},{"from":"javac","to":"bytecode","label":"tạo ra"},{"from":"bytecode","to":"jvm","label":"nạp"},{"from":"jvm","to":"win"},{"from":"jvm","to":"mac","label":"chạy trên"},{"from":"jvm","to":"linux"}]`.
- `diagram.icon` — `asset`, không bắt buộc, mẫu rỗng. Nếu có đường dẫn ảnh, ảnh 60 px hiện ở góc phải hàng kicker.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín, không có dải bên cạnh, rail, đĩa hay dải trang trí.
- Cột nội dung: `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` căn giữa; `y 0–240` và `1540–1920` chỉ nền.
- Nội dung chính trong cột: kicker `SƠ ĐỒ` (JetBrains Mono 34 px + sao SVG accent) rồi cột khối xếp dọc phủ hết chiều cao cột (1140 px). Mỗi khối rộng 840 px, cao >= 160 px, nền `card` (`#17283F`), viền hairline, bo góc 14 px; số thứ tự JetBrains Mono 34 px trong huy hiệu `card-strong`, nhãn Inter 600 54 px màu text; không có chữ dưới 28 px.
- Cạnh nối: đường SVG màu muted 6 px nối đáy khối nguồn xuống đỉnh khối đích, mũi tên đầu cuối, chấm accent `#4FC3F7` bán kính >= 24 px chạy từ nguồn tới đích; nhãn cạnh Inter 500 44 px đặt bên phải đường nối, giữa hai khối.
- Khi một nút có >= 2 nút lá liền kề ở cuối cột, chúng xếp thành nhóm pha-out bên phải (Windows, macOS, Linux).
- Hình chính >= 60% vùng an toàn; frame 0 có khối đầu tiên và kicker; không khung trống; không đè phụ đề.
- Một điểm accent mỗi khung trên nút/cạnh đang nói tới (chấm accent, viền nút nhấn); màu `warn` không dùng trong cảnh này.
- Phụ đề: 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang: các khối xếp trái → phải theo cạnh nối, mũi tên và chấm dữ liệu chạy ngang; kicker góc trên trái, icon góc trên phải; phụ đề dưới. Lề an toàn tối thiểu 80 px; chữ tối thiểu 28 px.

## Beats
Từ neo trong lời đọc → khối/cạnh tương ứng xuất hiện. Với mẫu 7 khối, cảnh 8 s:
- 0 s: khối 1 (`Hello.java`) và kicker có sẵn ở frame 0.
- ~0.35 s: cạnh 1 vẽ ra, chấm accent chạy từ `Hello.java` tới `javac`; ~0.9 s khối 2 hiện.
- ~1.3 s: cạnh 2 vẽ ra, chấm chạy; ~1.85 s khối 3 hiện.
- ~2.3 s: cạnh 3 vẽ ra, chấm chạy; ~2.8 s khối 4 (`JVM`) hiện.
- ~3.3 s: cạnh 4 vẽ ra, chấm chạy; ~3.8 s khối 5 hiện.
- Nhóm pha-out Windows/macOS/Linux vẽ sau; ~5.35 s nhấn nút `JVM` (nền `card-strong`, viền accent, bóng accent); ~6.45 s nhấn các nút lá.
Mỗi khối/cạnh mới là một nhịp; một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: khối đầu ở frame 0; mỗi khối sau trượt lên nhẹ; cạnh vẽ bằng `strokeDashoffset` từ độ dài về 0; chấm chạy bằng tween thuộc tính `cx`/`cy`; nhãn cạnh hiện mờ dần.
- Chỉ GSAP `fromTo`, không dùng `from`, không plugin DrawSVG/MotionPath (không có sẵn offline), không shader WebGL.
- Ra: fade-through/match-cut sang cảnh kế ở tầng dựng.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX (spec §5.4).

## SFX points
- Tối đa một `pop` nhẹ khi khối cuối hiện hoặc khi nhấn nút chính (~5.35 s); một SFX mỗi 4–5 s, không đặt ở hai cắt liền nhau.
- Nếu cảnh mở đầu phần mới, whoosh 400–500 ms đỉnh đúng khung cắt vào cảnh.

## Duration
TikTok 6–12 s (mẫu 8 s); YouTube 10–25 s. Nhiều hơn 5 khối thì tách cảnh hoặc gom nhóm.

## beginner vs tech
- `beginner` (L0): 3 khối, ví dụ đời thường (nguyên liệu → bếp → món ăn), không mã, không thuật ngữ.
- `tech` (L1–L4): 3–5 khối với dữ liệu thật (tên file, lệnh, tầng hệ thống); nhãn cạnh nêu hành động chính xác.

## Source note
Tự dựng HTML/SVG + GSAP; không dùng plugin DrawSVG/MotionPath vì không có sẵn offline (thay bằng `strokeDashoffset` và tween `cx`/`cy`). Bản 9:16 theo bố cục Q đã duyệt (nút >= 160 px, pha-out Windows/macOS/Linux, chấm accent >= 24 px), màu "night", cột x 120–960, y 240–1380.
