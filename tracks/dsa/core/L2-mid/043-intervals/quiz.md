# Quiz: Khoảng thời gian

Trả lời mà không mở lại bài.

1. Viết điều kiện hai khoảng `a` và `b` chồng lấn, khi chỉ chạm nhau thì không tính.
2. Vì sao sau khi sắp theo điểm đầu, chỉ cần so với khoảng cuối cùng đã gộp?
3. Gộp `[[1, 10], [2, 3], [11, 12]]`. Kết quả là gì? `max` cứu trường hợp nào?
4. Muốn giữ nhiều khoảng nhất thì sắp theo gì? Cho phản ví dụ khi sắp theo điểm đầu.
5. Bài phòng họp: ở cùng một mốc, vì sao phải xử lý kết thúc trước?
6. Với `[[1, 5], [2, 6], [5, 7]]` cần mấy phòng?
7. Chèn `[4, 8]` vào `[[1, 2], [3, 5], [6, 7], [9, 10]]`. Kết quả là gì?
8. Hệ thống tính `[1, 4]` và `[4, 5]` là chồng nhau. Phải đổi gì trong `min_meeting_rooms`?

<details><summary>Đáp án gợi ý</summary>

1. `a[0] < b[1] and b[0] < a[1]`.
2. Mọi khoảng đã gộp trước đó đều kết thúc trước khi khoảng cuối cùng bắt đầu, và khoảng mới bắt đầu không sớm hơn.
3. `[[1, 10], [11, 12]]`. `[2, 3]` nằm trong `[1, 10]`; không có `max` thì thành `[1, 3]`.
4. Theo điểm cuối. `[[1, 9], [2, 3], [4, 5]]`: sắp theo đầu chỉ giữ được 1, đúng ra là 2.
5. Để phòng vừa trống được dùng lại ngay. Ngược lại thì họp nối tiếp bị tính chồng nhau.
6. 2: lúc 5 giờ, cuộc đầu vừa trả phòng.
7. `[[1, 2], [3, 8], [9, 10]]`.
8. Ở cùng mốc phải xử lý bắt đầu trước kết thúc.

</details>
