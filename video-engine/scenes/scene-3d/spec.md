# Spec: `scene-3d`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính.

## Purpose
Hiển thị một khối 3D (mô hình, hình thể) khi 2D không đủ để giải thích không gian (ví dụ cấu trúc dữ liệu 3D, mô phỏng không gian).

## Engine
`three` (Three.js 0.184, nạp từ CDN như GSAP, chạy ngay trong trang HyperFrames và vẽ theo thời gian của timeline nên render ổn định). Scene: `video-engine/scenes/hyperframes/scene-3d/scene-3d.html`, dựng từ block registry `exploded-stack` (chồng lớp tách ra, nhãn từng lớp, rồi gộp lại). Hiện chỉ có bố cục 16:9.

## Slots (from catalog)
- `scene-3d.title` — `text`, bắt buộc: biến `title`, mẫu `"JVM chạy Java"`.
- `scene-3d.layers` — `json`, bắt buộc: bốn biến `layer_1`..`layer_4` (trên xuống dưới), mẫu `{"layer_1": "Mã nguồn .java", "layer_2": "Bytecode .class", "layer_3": "JVM", "layer_4": "Hệ điều hành"}`; màu `accent` = `--brand` của track.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín.
- Cột nội dung: `x 120–960`, `y 240–1380`; clip/khu vực 3D đặt ở trung tâm cột, không vượt `x ≤ 888` cho phần cần đọc; phụ đề `y 1400–1520`.
- Hình chính ≥ 60% vùng an toàn; frame 0 không trống (có mô hình hoặc khung chứa mô hình).

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, khu vực 3D đặt ở trung tâm khung ngang.

## Beats
Khối 3D xoay/transform theo mốc trong transcript; clip được seek đến thời điểm tương ứng từ `t`.

## In/Out motion
- Vào: clip/mô hình 3D fade-in, được seek từ `t = 0`.
- Three.js scenes phải render từ một thời điểm `t` đã cho (tua được), không chạy vòng `requestAnimationFrame` tự do.
- Chỉ GSAP `fromTo` cho lớp video-wrapper (opacity), không shader WebGL bên trong clip (clip là video đã render).
- Ra: fade-through/match-cut sang cảnh kế.

## Default transition
Cùng chủ đề, cảnh kế: fade-through/match-cut, không SFX.

## SFX points
Không SFX bắt buộc; tối đa 1 SFX mỗi 4–5 s.

## Duration
TikTok 6–12 s; YouTube 10–25 s.

## beginner vs tech
- `beginner` (L0): khối 3D đơn giản, hình dạng dễ nhận dạng.
- `tech` (L1–L4): mô hình 3D thật, tham số điều khiển rõ, chú thích bằng tiếng Việt.

## Source note
Clip/mô hình 3D được render bởi Three.js rồi đặt vào cảnh dưới dạng lớp video `<video muted>`. Không cài `three` cho tới khi Q duyệt. Giá trị và tham số phải khớp `lesson.md`.

## How the clip is mounted
Clip được gắn như một lớp video `<video muted>` (không phát âm thanh, âm thanh phụ thuộc vào voice-over lane của HyperFrames), tệp `.mov` có kênh alpha được đặt lên nền `night`. Thời lượng và mốc nhịp của clip lấy từ storyboard (từ neo → giây, lấy từ transcript) để clip ngoài vẫn khớp lời đọc. Mô hình phải có thể tua đến thời điểm `t` bất kỳ.
