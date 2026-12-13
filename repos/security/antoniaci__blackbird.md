# antoniaci/blackbird

- Link: https://github.com/antoniaci/blackbird
- Nhóm: security · Ngôn ngữ: Python · License: (chưa xác minh)
- Sao: 10,648 lúc 2026-12-13 · Release / commit mới nhất: (chưa xác minh — không có release trên GitHub)
- Đọc ngày: 2026-12-13

## Là gì
Blackbird là công cụ OSINT mạnh mẽ kết hợp tìm tên người dùng và email nhanh trên hơn 600 nền tảng với profilينغ AI miễn phí. Nó sử dụng các dự án cộng đồng như WhatsMyName để đảm bảo tỷ lệ giả dương thấp và kết quả chất lượng. Các tính năng: bộ lọc thông minh, xuất PDF/CSV mبقی, phân tích tự động — tất cả từ một CLI duy nhất. (Nguồn: README repo)

## Vấn đề nó giải quyết
Tìm dấu vết trực tuyến của một người qua tên người dùng hoặc email thủ công tốn thời gian và dễ bỏ sót. Blackbird tự động hóa quy trình này trên hàng trăm nền tảng.

## Cách hoạt động
Chạy `python blackbird.py --username <tên>` hoặc `--email <email>` để tìm kiếm qua các nền tảng (tích hợp WhatsMyName có 600+ trang). Có thể xuất kết quả ra PDF (`--pdf`). Có tích hợp AI miễn phí phân tích các trang tìm thấy tên người dùng/email và trả về profil hành vi và kỹ thuật của người dùng — chỉ gửi tên trang, không gửi dữ liệu nhạy cảm. Các file quan trọng: `blackbird.py`, `requirements.txt`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `git clone https://github.com/p1ngul1n0/blackbird && cd blackbird`
- `pip install -r requirements.txt`
- `python blackbird.py --username johndoe` hoặc `--email johndoe@example.com --pdf`
Yêu cầu: Python. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có.

## Ví dụ cụ thể
Input: `python blackbird.py --username johndoe --ai`
Output: Danh sách các nền tảng tìm thấy username johndoe, kèm profil AI (theo README) và tùy chọn xuất PDF. Ví dụ chi tiết xem README mục Usage.

## So sánh
| Blackbird | Sherlock |
|-----------|----------|
| Tìm username/email trên 600+ nền tảng + profilينغ AI | Chủ yếu tìm username trên nhiều trang |
| Xuất PDF/CSV, có AI profilできる | Xuất kết quả cơ bản hơn |

Dùng Blackbird khi cần tìm dấu vếtOSINT kèm profil AI; dùng Sherlock khi chỉ cần tra username nhanh.

## Hạn chế và rủi ro
- Công cụ OSINT, chỉ dùng trên hệ thống hoặc đối tượng có phép rõ ràng; có disclaimer chỉ dùng cho giáo dục.
- License không rõ ràng trên README (chưa xác minh).
- Không đưa ra hướng dẫn tấn công bước chi tiết trong README này.

## Dùng được cho code-ladder?
Không trực tiếp. Track security: chỉ dùng để hiểu OSINT và bảo vệ danh tính cá nhân; video nếu làm chỉ góc phòng thủ/hiểu OSINT, không hướng dẫn điều tra người khác.

## Ý tưởng video
- Không làm video: công cụ OSINT định hướng điều tra/tìm dấu vết người dùng, nội dung nhạy cảm và không có góc phòng thủ/học tập rõ ràng trong README; theo quy tắc, đánh "không làm video".

## Nguồn
- https://github.com/antoniaci/blackbird (README)
