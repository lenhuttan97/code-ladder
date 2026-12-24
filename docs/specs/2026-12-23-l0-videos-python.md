# Spec: video L0 python/core

Date: 2026-12-23 · Status: approved (uỷ quyền) · Khung chung: `2026-12-23-l0-videos-design.md` · Plan: `docs/plans/2026-12-23-l0-videos-python-plan.md`

## Người xem và mục tiêu

Người chưa từng lập trình. Sau playlist này họ hiểu biến, kiểu, rẽ nhánh, vòng
lặp, list bằng hình, đọc được lỗi quen thuộc, rồi mở `lesson.md` để gõ code.

## Hình xuyên suốt

Một thứ giữ một màu trong cả playlist: biến là **nhãn dán** (vàng), giá trị là
**món đồ** (xanh), lỗi là thẻ đỏ. Mỗi cảnh có tối đa một dòng code.

## Theme

Tông xanh và vàng theo logo Python, mức L0 (Q đã chọn, không đổi màu). Chi tiết ở
`docs/video-style.md`, "Theme theo phần đang làm".

## Từng bài

| Bài | Video ngắn giải quyết | Cú lật | Khối của video dài | Hình đời thường |
|---|---|---|---|---|
| 001 Python là gì | Python có phải tên con rắn? | Tên lấy từ nhóm hài Monty Python | Python là gì; ví dụ một dòng; sinh ra để làm gì; đường đi `.py` → bytecode → chạy; cài và kiểm tra; hai cách chạy; chương trình đầu tiên; ba lỗi; ưu, nhược; các lượt tự làm có đáp án | đầu bếp đọc công thức nấu ăn |
| 002 Biến | Dấu `=` trong code không phải "bằng" | gán lại thì giá trị cũ mất | nhãn và giá trị; phép gán, ghi đè; luật đặt tên; in nhiều thứ, `sep`, `end`; đổi chỗ hai biến; `NameError`, `SyntaxError`; các lượt đoán, tìm lỗi | nhãn dán lên món đồ, ngăn tủ |
| 003 Kiểu dữ liệu | Vì sao 42 khác "42" | cộng chuỗi với số bị lỗi | bốn kiểu, `type`; cộng và nối; `int`, `float`, `str`; `TypeError`, `ValueError`; `bool`; các lượt đoán, tìm lỗi | tờ tiền thật và chữ "năm mươi nghìn" trên giấy |
| 004 Toán tử | `/` và `//` khác nhau chỗ nào | `=` và `==` | bảy phép số học; thứ tự; so sánh; and, or, not; chia cho 0, sai kiểu; các lượt làm chung | chia bánh: mỗi người mấy chiếc, dư mấy chiếc |
| 005 Chuỗi | Chữ đầu tiên nằm ở số mấy | sửa một chữ trong chuỗi bị lỗi | chỉ số, chỉ số âm; cắt; nối, lặp; so sánh, `in`; f-string; bất biến; ba lỗi | đoàn tàu đánh số toa |
| 006 input | Gõ 20 mà máy tưởng là chữ | quên ép kiểu | `input` và lời nhắc; luôn trả chuỗi; `int`, `float`; `TypeError`, `ValueError`; các lượt đoán, tự làm | quầy lễ tân ghi lại mọi thứ bằng chữ |
| 007 if | Vì sao thứ tự `elif` quan trọng | nhánh rộng che nhánh hẹp | `if`, `else`, `elif` từ trên xuống; thụt lề; ba lỗi; các lượt đoán, tự làm | bảo vệ soát vé từng cửa |
| 008 match | Khi nào `match` gọn hơn `elif` | tên biến trong `case` luôn khớp | `match`, `case`; `_`; gộp `\|`; guard; cặp giá trị; ba lỗi | máy phân loại thư |
| 009 Vòng lặp | Vì sao chương trình chạy mãi không dừng | quên đổi biến | `while`; `for` và `range`; cộng dồn; `break`, `continue`; ba lỗi | chạy vòng quanh sân, đếm vòng |
| 010 List | Sửa `b` mà `a` cũng đổi | hai tên, một list | tạo, đọc, cắt; thêm, xoá, sửa, sắp xếp; duyệt; chép; ba lỗi | hai nhãn dán trên một tủ |
| 011 Đoán số | Máy nghĩ ra số bí mật thế nào | seed cố định thì "ngẫu nhiên" lặp lại | `random`; vòng lặp trò chơi; lịch sử; giới hạn lượt; ba lỗi | trò đoán số lớn hơn, nhỏ hơn |

## Lưu ý riêng

- Phiên bản Python trong bài 001 (3.15.3) phải kiểm lại ở trang chính thức ngay
  trước khi làm kịch bản, vì đã có ngày trong bài.
- Bài 001 dài (cài đặt ba hệ điều hành): video chỉ chiếu cách kiểm tra
  `python3 --version`, chi tiết từng hệ điều hành để ở mô tả.
- Các lỗi (`NameError`, `TypeError`, …) đọc tên và nói nghĩa bằng tiếng Việt.
