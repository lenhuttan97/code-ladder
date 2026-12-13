# kajisho5/ffmpeg-skill

- Link: https://github.com/kajisho5/ffmpeg-skill
- Nhóm: media · Ngôn ngữ: Python · License: MIT
- Sao: 16,380 lúc 2026-12-13 · Release / commit mới nhất: v4.40.16 (2026-12-10)
- Đọc ngày: 2026-12-13

## Là gì
ffmpeg-skill là kỹ năng agent (Agent Skills) cho Claude Code, Cursor, Codex và mọi khách MCP đọc `SKILL.md`: "Cho agent code của bạn một trình biên tập video." Nó giảng dạy cho agent một quy trình cố định (kiểm tra → chỉnh sửa không làm mất dữ liệu nếu có thể → kiểm tra → xác thực) và đóng gói 41 công cụ làm việc thực tế với `ffmpeg`/`ffprobe`: cắt, nối, xóa im lặng, fit thời gian và tỷ lệ khung hình, phụ đề và karaoke, lớp phủ và đồ họa chuyển động, HDR→SDR và LUT, dọn dẹp âm thanh, đồng bộ không sai lệch, multicam, đo intensity âm thanh, kiểm tra giao hàng, hiển thị toàn bộ dự án, xử lý hàng loạt thư mục. (Nguồn: README repo)

## Vấn đề nó giải quyết
Một agent "biết FFmpeg" vẫn đoán: nó giả định khung hình mỗi giây, chọn codec bộ chứa không chịu, mã hóa lại file chỉ cần sao chép dòng, và báo "xong" mà không mở kết quả. ffmpeg-skill lấy sự đoán đoán ra bằng cách bắt đầu mọi công việc từ `probe.py`, dùng công cụ có đối số kiểu, không chạy qua shell, và kiểm tra kết quả sau khi thực thi.

## Cách hoạt động
Mọi công việc bắt đầu bằng `probe.py`; agent quyết định từ thời gian đo được, fps, độ phân giải, màu và bố cục âm thanh, không phải từ tên file. Mỗi thao tác là một script có đối số kiểu. Không có bộ lọc đồ thị nào được chấp nhận từ người gọi. Hợp đồng `contract --json` ghi rõ, cho mỗi công cụ, đầu vào, đầu ra, thành phần FFmpeg cần và cách kết quả được xác thực; bề mặt MCP được xuất từ nó. Sau khi thực thi, kết quả được kiểm tra, đối chiếu với spec đích và, khi ảnh thay đổi, xem như một trang liên hệ. Nguồn quan trọng: `SKILL.md`, `contract --json`, `probe.py`, `check.py`, `look.py`, `tools/`.

Luồng: probe source → chọn công cụ → xây dựng lệnh FFmpeg (không qua shell) → chạy → probe kết quả → xác thực → báo cáo.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `npx ffmpeg-skill setup` (cài skill cho mọi agent tìm thấy trên máy, cài FFmpeg nếu chưa có, kết thúc bằng `doctor`)
- Hoặc từng bước: cài FFmpeg (`sudo apt install ffmpeg` / `brew install ffmpeg-full` / `winget install --id Gyan.FFmpeg -e`), rồi `npx ffmpeg-skill`
Yêu cầu: `ffmpeg` và `python3` trên PATH; Node 16+, Python 3.10+. Không cần cloud, không cần khóa API, không phụ thuộc Python. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (xử lý video cục bộ qua CPU/FFmpeg; mã hóa video có thể chậm).

## Ví dụ cụ thể
Input: `caption.py --animate pop --karaoke` (tạo phụ đề động kiểu karaoke); `fit.py --aspect 9:16 --fit crop` (chuyển 16:9 sang 9:16); `silence.py --threshold -35` (xóa im lặng); `loudness.py -I -14 --tp -1` (chuẩn hóa intensity âm thanh). Mỗi lệnh có bản demo hình ảnh kèm theo trong `docs/demos/`. Output: file video đã chỉnh sửa, kèm thông tin thời gian/kích thước/intensity được probes.

## So sánh
| ffmpeg-skill | OpenCLI |
|--------------|---------|
| Chỉnh sửa video cục bộ qua FFmpeg, agent gọi công cụ kiểu | Tự động hóa trình duyệt qua Chrome đã đăng nhập |
| Không cloud, không khóa API, Python stdlib | Node.js, tiện ích mở rộng trình duyệt, 170+ adapter trang web |
| Dành cho chỉnh sửa video | Dành cho điều hướng/trích xuất web |

Dùng ffmpeg-skill khi cần chỉnh sửa video cục bộ qua agent; dùng OpenCLI khi cần điều khiển trang web qua trình duyệt đã đăng nhập.

## Hạn chế và rủi ro
- Không quyết định điều gì nên cắt, liệu giao hàng có được phê duyệt, hay phụ đề nên nói gì (việc đó thuộc "não" ở trước engine, không bên trong).
- Mã hóa video trên CPU có thể chậm nếu không có GPU rời.
- License MIT, dùng được tự do.

## Dùng được cho code-ladder?
Có. Track media: giúp agent học chỉnh sửa video cục bộ và kiểm tra kết quả; hữu ích cho pipeline video sinh từ AI và làm việc với agent.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: media · Độ dài ước tính: 7 phút
- Tiêu đề: "Cho agent code một trình biên tập video cục bộ với ffmpeg-skill"
- Dàn ý:
  - Môi: Agent viết code vẫn đoán khi dùng FFmpeg (chọn sai codec, mã hóa lại không cần, không kiểm tra kết quả).
  - Hứa: ffmpeg-skill bắt đầu mỗi công việc bằng probe, dùng công cụ kiểu và xác thực kết quả trước khi báo xong.
  - Giải thích với sơ đồ động: probe source → chọn công cụ → xây dựng lệnh FFmpeg → chạy → probe kết quả → xác thực.
  - Code-demo: `npx ffmpeg-skill setup`, rồi nhắn agent "cắt đoạn video này thành 9:16 và thêm phụ đề karaoke" (theo README, chưa chạy thử thực tế).
  - So sánh: ffmpeg-skill vs OpenCLI (chỉnh sửa video cục bộ vs điều khiển trình duyệt).
  - Lỗi hay gặp: bỏ qua bước probe, chấp nhận bộ lọc đồ thị từ người gọi, không kiểm tra đầu ra.
  - Chốt: ffmpeg-skill phù hợp khi muốn chỉnh sửa video cục bộ an toàn qua agent.
- Sơ đồ động cần vẽ: Luồng probe → công cụ kiểu → lệnh FFmpeg → kiểm tra kết quả → báo cáo.

## Nguồn
- https://github.com/kajisho5/ffmpeg-skill (README)
