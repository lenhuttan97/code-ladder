# Quiz: Ngày giờ và Intl

Trả lời mà không mở lại bài.

1. `Date` lưu gì bên trong? Nó có nhớ múi giờ không?
2. Vì sao nên lưu thời điểm bằng UTC rồi mới đổi khi hiển thị?
3. `new Date(2026, 0, 31)` là ngày nào?
4. `new Date('2026-05-10')` và `new Date('2026-05-10T00:00')` khác nhau thế nào trên máy ở Việt Nam?
5. Người dùng sinh ngày 2000-02-29. Đây là thời điểm hay ngày trên lịch? Nên lưu dạng gì?
6. Viết đoạn in `1250000` thành tiền Việt.
7. Danh sách tên khách tiếng Việt sắp bằng `sort()` bị sai chỗ nào? Sửa ra sao?
8. `if (order.date === today)` với hai `Date` cùng thời điểm luôn sai. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Số mili giây từ 1970-01-01 UTC. Không.
2. Một thời điểm chỉ có một giá trị UTC, so sánh và sắp xếp được, không phụ thuộc máy.
3. 31 tháng 1: tháng đếm từ 0.
4. Chuỗi đầu là 0 giờ UTC, tức 7 giờ sáng ở Việt Nam; chuỗi sau là 0 giờ sáng ở Việt Nam.
5. Ngày trên lịch. Lưu chuỗi `'2000-02-29'` hoặc `Temporal.PlainDate`.
6. `new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(1250000)`.
7. Tên bắt đầu bằng chữ có dấu nằm cuối danh sách. Dùng `new Intl.Collator('vi').compare`.
8. `===` so danh tính của object. So `getTime()`.

</details>
