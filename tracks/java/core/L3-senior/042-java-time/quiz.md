# Quiz: java.time

Trả lời mà không mở lại bài.

1. Chọn kiểu: sinh nhật; thời điểm khách trả tiền; giờ mở cửa; chuyến bay Hà Nội – Tokyo.
2. `LocalDate.of(2026, 1, 31).plusMonths(1)` cho gì? Cộng thêm một tháng nữa thì sao?
3. Tìm lỗi: `date.plusDays(1); return date;`
4. Mẫu `dd/mm/yyyy` sai ở đâu?
5. Vì sao `plusDays(1)` và `plusHours(24)` có thể khác nhau?
6. Báo cáo "doanh thu hôm nay" ở Việt Nam thiếu các đơn từ 0 tới 7 giờ sáng. Nguyên nhân có thể là gì?
7. Người dùng nhập `31/02/2026`. Mặc định Java làm gì? Muốn từ chối thì làm thế nào?
8. Viết chữ ký phương thức `isOverdue` sao cho test được mà không chờ tới ngày.

<details><summary>Đáp án gợi ý</summary>

1. `LocalDate`; `Instant`; `LocalTime`; `ZonedDateTime`.
2. 28/02. Cộng tiếp ra 28/03, không phải 31/03; nên luôn tính từ ngày gốc.
3. Kết quả bị bỏ; `date` không đổi.
4. `mm` là phút; tháng là `MM`.
5. Ngày chỉnh giờ mùa hè có 23 hoặc 25 giờ.
6. Tính "hôm nay" theo UTC: ngày UTC bắt đầu lúc 7 giờ sáng Việt Nam.
7. Đổi thành 28/02. Dùng `ResolverStyle.STRICT` với `uuuu`.
8. `boolean isOverdue(Clock clock)` hoặc nhận `LocalDate today`.

</details>
