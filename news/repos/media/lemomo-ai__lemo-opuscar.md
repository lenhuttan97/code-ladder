# lemomo-ai/lemo-opuscar

- Link: https://github.com/lemomo-ai/lemo-opuscar
- Nhóm: media · Ngôn ngữ: JavaScript · License: NOASSERTION (xem LICENSE; chưa xác minh rõ)
- Sao: 29,205 lúc 2026-12-13 · Release / commit mới nhất: v2.0.0 (2026-11-12)
- Đọc ngày: 2026-12-13

## Là gì
Lemo-Opuscar là kỹ năng để agent lập trình làm phim: "99 kiểu phim cho agent code của bạn. Chọn một kiểu, mang câu chuyện của bạn, và agent làm phim, hoàn toàn bằng mã." Mọi kiểu có một bộ phim thử ngắn làm bằng mã và một trang có ảnh tĩnh, những gì nó phù hợp và `STYLE.md` agent tuân theo. Agent đọc ba hướng dẫn (`DIRECTOR.md`, `TECHNIQUE.md`, `STYLE.md`) và làm việc như một studio nhỏ: vẽ trang canvas/WebGL khung hình một khung hình, bản nhạc gốc từ thư viện mẫu miễn phí, và lời thuyết Thuyết-minh bằng TTS. Không có sinh video AI, không có video sẵn có. (Nguồn: README repo)

## Vấn đề nó giải quyết
Người muốn làm phim ngắn bằng mã nhưng không có công cụ kết hợp phong cách, phân đoạn phim, âm thanh và thuyết-minh vào một quy trình agent duy nhất. Lemo-Opuscar cung cấp thư viện 99 kiểu và quy trình agent từ kiểu → phân đoạn → render → âm thanh.

## Cách hoạt động
Người dùng chọn kiểu từ thư mục kiểu, xem bộ phim thử, rồi nhắn agent một câu: "Làm một phim theo kiểu Neon Tubes về trang trà cà phè của gia đình tôi." Agent sau đó đọc `DIRECTOR.md` (cách đạo diễn: câu chuyện, âm thanh, nhịp độ, máy quay, diễn xuất, tự kiểm tra), `TECHNIQUE.md` (cách xây dựng: vẽ khung hình một khung hình, giọng nói, nhạc, trộn thanh), và `STYLE.md` của kiểu (kiếng đó trông và nghe như thế nào; câu chuyện là của bạn). Nguồn quan trọng: `DIRECTOR.md`, `TECHNIQUE.md`, `styles/<style>/STYLE.md`, `styles/README.md`.

Luồng: chọn kiểu → viết yêu cầu một câu → agent đọc 3 hướng dẫn → render khung hình → thu âm/TTS → trộn thanh → xuất phim.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `claude plugin marketplace add lemomo-ai/lemo-opuscar` rồi `claude plugin install lemo-opuscar@lemolab`
- Hoặc clone repo, rồi chạy `claude` trong thư mục
Yêu cầu: Node 20+, ffmpeg 7+, Python 3.11+ (hoặc uv); agent cài phần còn lại. Ubuntu 24.04 ships ffmpeg 6.1, quá cũ: dùng bản build tĩnh. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có cho render canvas/WebGL, nhưng làm phim lấy 30–60 phút và nhiều token.

## Ví dụ cụ thể
Input: "Làm một phim 45 giây theo kiểu水color về trang trà cà phè của gia đình tôi. Giọng văn nữ ấm áp."
Output: Bộ phim ngắn làm bằng mã (canvas/WebGL), có thuyết-minh TTS và bản nhạc gốc, xuất ở 1920×1080 24 fps. Ví dụ chi tiết xem README mục How it works và gallery tại lemomo-ai.github.io/lemo-opuscar/.

## So sánh
| Lemo-Opuscar | ffmpeg-skill |
|--------------|--------------|
| Làm phim hoàn toàn bằng mã (canvas/WebGL + TTS + nhạc) | Chỉnh sửa video tồn tại qua FFmpeg |
| 99 kiểu phim, agent đạo diễn studio nhỏ | 41 công cụ cắt/nối/phụ đề/âm thanh |
| Dành cho tạo phim mới từ ý tưởng | Dành cho chỉnh sửa video đã có |

Dùng Lemo-Opuscar khi muốn tạo phim ngắn từ ý tưởng bằng mã; dùng ffmpeg-skill khi cần chỉnh sửa video đã quay sẵn.

## Hạn chế và rủi ro
- Làm phim lấy khoảng 30–60 phút và nhiều token.
- Ba kiểu vẽ nhân vật bằng trình sinh ảnh bạn mang theo (Manga Panels, Text Flash Cuts, Comic History Cartoon); không có trình sinh ảnh thì ba kiểu này không bắt đầu, mọi kiểu khác không cần.
- License ghi NOASSERTION trên GitHub, cần xem LICENSE trước khi dùng trong sản phẩm.

## Dùng được cho code-ladder?
Có. Track media: tạo phim ngắn bằng mã qua agent; hữu ích cho pipeline video sinh từ AI.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: media · Độ dài ước tính: 7 phút
- Tiêu đề: "Làm phim ngắn hoàn toàn bằng mã với Lemo-Opuscar"
- Dàn ý:
  - Môi: Muốn làm phim ngắn nhưng không có công cụ kết hợp phong cách, ảnh, âm thanh và thuyết-minh cho agent.
  - Hứa: Lemo-Opuscar cho agent làm phim hoàn toàn bằng mã qua 99 kiểu và ba hướng dẫn đạo diễn/kỹ thuật/kiểu.
  - Giải thích với sơ đồ động: chọn kiểu → yêu cầu một câu → agent đọc DIRECTOR/TECHNIQUE/STYLE → render khung hình → TTS + nhạc → trộn thanh → xuất phim.
  - Code-demo: cài skill qua Claude Code, rồi nhắn "làm một phim 45 giây kiểu nước màu về trang trà cà phè" (theo README, chưa chạy thử thực tế).
  - So sánh: Lemo-Opuscar vs ffmpeg-skill (tạo phim bằng mã vs chỉnh sửa video có sẵn).
  - Lỗi hay gặp: bỏ qua yêu cầu ffmpeg 7+/Node 20+, chọn kiểu cần trình sinh ảnh mà không có.
  - Chốt: Lemo-Opuscar phù hợp khi muốn tạo phim ngắn bằng mã mà không quay thực tế.
- Sơ đồ động cần vẽ: Kiểu → yêu cầu → ba hướng dẫn → render khung hình/âm thanh → phim xuất ra.

## Nguồn
- https://github.com/lemomo-ai/lemo-opuscar (README)
