# Spec: video L0 python/core

Date: 2026-12-23 · Status: approved (uỷ quyền) · Khung chung: `2026-12-23-l0-videos-design.md` · Plan: `docs/plans/2026-12-23-l0-videos-python-plan.md`

## Người xem và mục tiêu

Người chưa từng lập trình. Sau playlist này họ hiểu biến, kiểu, rẽ nhánh, vòng
lặp, list bằng hình, đọc được lỗi quen thuộc, rồi mở `lesson.md` để gõ code.

## Hình xuyên suốt

Một thứ giữ một màu trong cả playlist: biến là **nhãn dán** (vàng), giá trị là
**món đồ** (xanh), lỗi là thẻ đỏ. Mỗi cảnh có tối đa một dòng code.

## Từng bài

| Bài | Video ngắn giải quyết | Cú lật | Khối của video dài | Hình đời thường |
|---|---|---|---|---|
| 001 Python là gì | Python có phải tên con rắn? | Tên lấy từ nhóm hài Monty Python | Python là gì; sinh ra để làm gì; đường đi `.py` → bytecode → chạy; cài và kiểm tra; hai cách chạy; ưu, nhược | thông dịch viên đọc công thức nấu ăn |
| 002 Biến | Dấu `=` trong code không phải "bằng" | gán lại thì giá trị cũ mất | nhãn và giá trị; luật đặt tên; in nhiều thứ; `NameError` | nhãn dán lên hộp |
| 003 Kiểu dữ liệu | Vì sao 42 khác "42" | cộng chuỗi với số bị lỗi | bốn kiểu; đổi kiểu; `int("12.5")` lỗi; đúng/sai | tờ tiền thật và chữ "50 nghìn" trên giấy |
| 004 Toán tử | `/` và `//` khác nhau chỗ nào | `=` và `==` | số học; thứ tự; so sánh; and, or, not | chia kẹo: mỗi người mấy cái, dư mấy cái |
| 005 Chuỗi | Vì sao máy đếm từ 0 | sửa một chữ trong chuỗi bị lỗi | dãy ký tự; cắt; nối; f-string; bất biến | toa tàu đánh số |
| 006 input | Nhập 18 mà máy tưởng là chữ | quên ép kiểu | `input` luôn trả chuỗi; `int`, `float`; ba lỗi | quầy lễ tân ghi lại mọi thứ bằng chữ |
| 007 if | Vì sao thứ tự `elif` quan trọng | nhánh rộng che nhánh hẹp | `if`; `elif` từ trên xuống; thụt lề là cú pháp | bảo vệ soát vé từng cửa |
| 008 match | Khi nào `match` gọn hơn `elif` | tên biến trong `case` luôn khớp | chọn nhánh; `_`; gộp `\|`; guard; cặp giá trị | máy phân loại thư |
| 009 Vòng lặp | Vì sao chương trình chạy mãi không dừng | quên đổi biến | `while`; `for` và `range`; `break`, `continue`; cộng dồn | chạy vòng quanh sân, đếm vòng |
| 010 List | Sửa `b` mà `a` cũng đổi | hai tên, một list | tạo, cắt; thêm, xoá; duyệt; chép bằng `a[:]` | hai nhãn dán trên một tủ |
| 011 Đoán số | Máy nghĩ ra số bí mật thế nào | seed cố định thì "ngẫu nhiên" lặp lại | số bí mật; vòng lặp trò chơi; lịch sử; giới hạn lượt | trò đoán số lớn hơn, nhỏ hơn |

## Lưu ý riêng

- Phiên bản Python trong bài 001 (3.15.3) phải kiểm lại ở trang chính thức ngay
  trước khi làm kịch bản, vì đã có ngày trong bài.
- Bài 001 dài (cài đặt ba hệ điều hành): video chỉ chiếu cách kiểm tra
  `python3 --version`, chi tiết từng hệ điều hành để ở mô tả.
- Các lỗi (`NameError`, `TypeError`, …) đọc tên và nói nghĩa bằng tiếng Việt.
