# LadybirdBrowser/ladybird

- Link: https://github.com/LadybirdBrowser/ladybird
- Nhóm: apps · Ngôn ngữ: Rust · License: BSD-2-Clause
- Sao: 71,565 lúc 2026-12-13 · Release / commit mới nhất: 2026.50.1 (2026-12-10)
- Đọc ngày: 2026-12-13

## Là gì
Ladybird là trình duyệt web độc lập thực sự, dùng engine mới dựa trên các tiêu chuẩn web. Phần mềm alpha, nên một số trang web sẽ không hoạt động và đôi khi bị crash. Có kiến trúc multi-process (một quy trình UI chính, quy trình WebContent renderer và các quy trình trợ trợ cho mạng, giải mã ảnh, hợp thành và phương tiện). Các tài liệu từ các trang khác chạy trong các quy trình renderer riêng, được c consideraba tách biệt khỏi hệ thống. Giải mã ảnh và kết nối mạng được thực hiện ngoài quy trình, riêng cho mỗi trang, để強 kháng hơn trước nội dung độc hại. Nhiều thư viện cốt lõi thừa kế từ SerenityOS: LibWeb (render web), LibJS (JavaScript), LibWasm, LibCrypto/LibTLS, LibHTTP, LibGfx, LibUnicode, LibMedia, LibCore, LibIPC. (Nguồn: README repo)

## Vấn đề nó giải quyết
Hầu hết trình duyệt web hiện đại dựa trên Chromium hoặc WebKit, tạo sự thiếu đa dạng về engine. Ladybird muốn xây dựng một trình duyệt hoàn chỉnh, có thể dùng cho web hiện đại với engine độc lập mới.

## Cách hoạt động
Kiến trúc multi-process: quy trình UI chính, quy trình WebContent renderer, quy trình trợ trợ cho mạng/giải mã ảnh/hợp thành/média. Tài liệu từ các trang khác chạy trong quy trình renderer riêng, c considerando tách biệt. Các thư viện cốt lysed từ SerenityOS. Nguồn quan trọng: `Documentation/`, `LibWeb/`, `LibJS/`, `LibHTTP/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Tải bản phát hành alpha cho Linux hoặc macOS từ ladybird.org/download/
- Hoặc build từ nguồn theo `Documentation/BuildInstructionsLadybird.md`
- Chạy trên Linux, macOS, Windows (WSL2) và nhiều \*Nix khác
Yêu cầu: nhiều tài nguyên để build từ nguồn. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có cho chạy trình duyệt; build từ nguồn cần nhiều RAM và thời gian.

## Ví dụ cụ thể
Sau khi cài, mở trình duyệt Ladybird và truy cập các trang web (alpha, một số trang có thể không hoạt động). Ví dụ chi tiết xem README mục How do I run this.

## So sánh
| Ladybird | Chrome/Firefox |
|----------|----------------|
| Engine độc lập mới, không dựa Chromium/WebKit | Dựa trên Chromium (Chrome, Edge, v.v.) hoặc Gecko (Firefox) |
| Phiên bản alpha, nhiều trang chưa hoạt động | ổn định, hỗ trợ hầu hết trang web |
| Kiến trúc multi-process, sandbox mỗi trang | Cũng có multi-process và sandbox |

Dùng Ladybird khi muốn dùng/đóng góp cho trình duyệt có engine độc lập; dùng Chrome/Firefox khi cần duyệt web ổn định hàng ngày.

## Hạn chế và rủi ro
- Phần mềm alpha: một số trang web không hoạt động, đôi khi crash.
- Build từ nguồn phức tạp, cần nhiều tài nguyên.
- License BSD-2-Clause, dùng được tự do.

## Dùng được cho code-ladder?
Có. Track apps: tìm hiểu kiến trúc trình duyệt web, multi-process và sandbox; hữu ích cho pipeline video về hệ thống và trình duyệt.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: apps · Độ dài ước tính: 8 phút
- Tiêu đề: "Kiến trúc trình duyệt web độc lập Ladybird"
- Dàn ý:
  - Môi: Hầu hết trình duyệt hiện đại dựa Chromium/WebKit, thiếu sự đa dạng engine.
  - Hứa: Ladybird là trình duyệt độc lập thực sự với engine mới dựa trên tiêu chuẩn web, kiến trúc multi-process.
  - Giải thích với sơ đồ động: quy trình UI chính ↔ quy trình WebContent renderer ↔ quy trình trợ trợ (mạng, ảnh, media); mỗi trang trong renderer riêng, được c considerando tách biệt.
  - Code-demo: tải bản alpha từ ladybird.org, mở và truy cập web (theo README, không build mã).
  - So sánh: Ladybird vs Chrome/Firefox (engine độc lập alpha vs engine phổ biến ổn định).
  - Lỗi hay gặp: mong đợi mọi trang web hoạt động tốt trên phiên bản alpha.
  - Chốt: Ladybird phù hợp khi muốn khám phá và đóng góp cho trình duyệt web có engine độc lập.
- Sơ đồ động cần vẽ: Kiến trúc multi-process: UI process, WebContent renderer processes, helper processes (network/image decode/compositing/media).

## Nguồn
- https://github.com/LadybirdBrowser/ladybird (README)
