# Quiz: Khoảng (Hard)

Trả lời mà không mở lại bài.

1. Xử lý offline là gì? Khi nào không dùng được?
2. Bài 1851: heap sắp theo gì, và mỗi phần tử mang theo thông tin gì nữa? Vì sao?
3. Khoảng `[2, 4]`, `[3, 9]`, câu hỏi `[5, 3]`. Chạy tay và viết kết quả đúng thứ tự.
4. Xóa lười là gì? Vì sao để một khoảng hết hạn nằm trong heap mà không sai?
5. Nếu câu hỏi không được sắp tăng dần thì xóa lười còn đúng không?
6. Đếm số khoảng chứa một điểm: vì sao được phép sắp riêng đầu và cuối?
7. Khoảng tính cả hai đầu. Bỏ khoảng khi `end < query` hay `end <= query`?
8. Trong Node.js, `queries.sort()` gây ra hai lỗi. Hai lỗi nào?

<details><summary>Đáp án gợi ý</summary>

1. Nhận hết câu hỏi rồi trả lời theo thứ tự tiện nhất. Không dùng được khi phải trả lời ngay từng câu.
2. Theo độ dài; mang theo điểm cuối để biết hết hạn. Đề hỏi khoảng ngắn nhất.
3. Câu 3: khoảng dài 3. Câu 5: `[2, 4]` hết hạn, còn dài 7. Kết quả `[7, 3]`.
4. Chỉ bỏ phần tử hết hạn khi nó lên đỉnh. Ta chỉ đọc đỉnh, nên phần tử nằm dưới không ảnh hưởng.
5. Không. Khoảng đã bị bỏ có thể lại cần cho câu hỏi nhỏ hơn.
6. Số đang mở bằng số đã bắt đầu trừ số đã kết thúc; không cần biết cặp nào.
7. `end < query`.
8. Sắp theo chuỗi thay vì theo số, và sửa mảng gốc nên mất thứ tự câu hỏi.

</details>
