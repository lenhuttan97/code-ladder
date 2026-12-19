# Spec: `formula`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính.

## Purpose
Hiển thị công thức toán biến hình từng ký hiệu, đồ thị toán (render bằng ManimCE và đặt vào cảnh dưới dạng lớp video).

## Engine
`manim` (ManimCE 0.22.1, Cairo, CPU, tại `video-engine/clips/manim/`). Chưa có LaTeX: `Tex`/`MathTex` thất bại cho tới khi Q duyệt cài TeX Live, nên công thức phải vẽ bằng các đối tượng Manim thuần (Text, MathTex thay thế bằng VGroup+Text nếu cần) và xuất `.webm` (VP9, có alpha; Chromium không phát alpha của `.mov`).

## Slots (from catalog)
- `formula.clip` — `path`, bắt buộc, đường dẫn tệp clip `.webm` đã render (có alpha), mẫu: `"assets/formula_hash_index.webm" (WebM VP9 có alpha: `uv run manim -qh --transparent --format webm <file> <Scene>`)`.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín.
- Cột nội dung: `x 120–960`, `y 240–1380`; clip công thức đặt ở trung tâm cột, kích thước tự điều khiển nhưng không vượt `x ≤ 888` cho phần cần đọc; phụ đề `y 1400–1520`.
- Hình chính ≥ 60% vùng an toàn; frame 0 không trống (có công thức hoặc khung chứa công thức).

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, clip đặt ở trung tâm khung ngang.

## Beats
Công thức biến hình theo lời đọc: mỗi ký hiệu/thành phần hiện theo mốc trong transcript; clip được seek đến thời điểm tương ứng.

## In/Out motion
- Vào: clip công thức fade-in (hoặc được seek từ `t = 0`).
- Chỉ GSAP `fromTo` cho lớp video-wrapper (opacity), không shader WebGL bên trong clip (clip là video đã render).
- Ra: fade-through/match-cut sang cảnh kế.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX.

## SFX points
Không SFX bắt buộc; nếu công thức là khám phá kết quả, có thể một `riser → impact` (~0.5 s); tối đa 1 SFX mỗi 4–5 s.

## Duration
TikTok 6–12 s; YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): công thức đơn giản, hình ảnh trực quan, ít ký hiệu.
- `tech` (L1–L4): công thức thật, biến hình từng ký hiệu, chú thích bằng tiếng Việt.

## Source note
Clip được render bởi ManimCE tại `video-engine/clips/manim/` rồi đặt vào cảnh dưới dạng lớp video `<video muted>`, `.mov` có alpha. Không chép mã registry. Công thức và giá trị phải khớp `lesson.md`.

## How the clip is mounted
Clip được gắn như một lớp video `<video muted>` (không phát âm thanh, âm thanh phụ thuộc vào voice-over lane của HyperFrames), tệp `.mov` có kênh alpha được đặt lên nền `night`. Thời lượng và mốc nhịp của clip lấy từ storyboard (từ neo → giây, lấy từ transcript) để clip ngoài vẫn khớp lời đọc.
