# Spec: video L0 dsa/core

Date: 2026-12-23 · Status: approved (uỷ quyền) · Khung chung: `2026-12-23-l0-videos-design.md` · Plan: `docs/plans/2026-12-23-l0-videos-dsa-plan.md`

## Người xem và mục tiêu

Người chưa biết thuật toán. Sau 8 video họ chạy được từng thuật toán bằng tay và
nói được vì sao cách này nhanh hơn cách kia. Không cần code.

## Hình xuyên suốt

Dữ liệu là các ô có giá trị thật. Ô đang xét màu vàng, ô đã xong màu xanh lá, ô bị
loại mờ đi. Mỗi bước có bộ đếm "số bước". Chuyển động là phần dạy chính, nên bài
nào cũng có ít nhất một lần chạy tay từ đầu tới cuối trên màn hình.

## Từng bài

| Bài | Video ngắn giải quyết | Cú lật | Khối của video dài | Hình đời thường |
|---|---|---|---|---|
| 000 DSA, Big-O | Cùng một việc, vì sao chậm hơn hàng triệu lần? | không đo bằng giây | DSA là gì; hai cách tìm tên; Big-O; ba quy tắc; bộ nhớ | tìm tên trong danh bạ |
| 001 Mảng, danh sách liên kết | Đọc nhanh hay chèn nhanh? | danh sách liên kết chèn nhanh chỉ khi đã đứng đúng chỗ | bộ nhớ; mảng; liên kết; so ba việc | dãy tủ khoá; mảnh giấy chỉ đường |
| 002 Stack, queue | Nút Back nhớ trang cũ thế nào? | gọi hàm lồng quá sâu thì tràn stack | LIFO; call stack; FIFO; mảng vòng | chồng đĩa; hàng người ở quầy |
| 003 Bảng băm | Tìm một tên trong một bước, được không? | hai tên rơi vào một ngăn | hàm băm; va chạm; hệ số tải; map và set | tủ gửi đồ có số |
| 004 Đệ quy | Hàm tự gọi chính nó mà không chạy mãi? | quên điểm dừng | hai phần bắt buộc; call stack; tính lại việc cũ | hỏi người đứng trước "bạn thứ mấy?" |
| 005 Cây | Vì sao cây tìm nhanh, có lúc lại chậm? | cây lệch thành một hàng dài | tên các phần; BST; chiều cao; ba cách duyệt | cây gia phả |
| 006 Đồ thị | Bạn quen người lạ qua mấy người? | quên đánh dấu "đã thấy" thì đi vòng mãi | đỉnh, cạnh; hướng; cách lưu; BFS từng lớp | sóng lan trên mặt nước |
| 007 Tìm và sắp xếp | Vì sao quicksort nhanh, có lúc rất chậm? | cái mốc quyết định | tìm nhị phân; selection; insertion; chia để trị; quicksort | xếp bài trên tay |

## Lưu ý riêng

- Cảnh `board` thiếu dãy ô đổi chỗ và cây. Trước khi làm track này, dựng cảnh
  `cells` (dãy ô, con trỏ, đổi chỗ) và `graph` (nút đặt theo toạ độ), điều khiển
  bằng danh sách bước có từ neo.
- Đọc ký hiệu: `O(1)` là "ô một", `O(n)` là "ô en", `O(log n)` là "ô lóc en",
  `O(n²)` là "ô en bình phương".
- Tên sách chỉ nằm trong `sources` của bài, không đưa lên video.
- Kiểm từng bước chạy tay bằng một script nhỏ trước khi đưa số lên màn hình.
