# Quiz: Saga

Trả lời mà không mở lại bài.

1. Vì sao không dùng được `BEGIN ... COMMIT` cho ba service có ba database?
2. Bước 1, 2 xong, bước 3 bị từ chối. Liệt kê các việc tiếp theo theo đúng thứ tự.
3. Bước bù khác `ROLLBACK` ở điểm nào mà khách nhìn thấy được?
4. Sắp thứ tự hợp lý: gửi email xác nhận, trừ tiền, giữ hàng. Vì sao?
5. Bước 2 báo lỗi hết giờ mạng. Bù ngay hay làm gì khác?
6. Orchestration hay choreography cho luồng 7 bước có rẽ nhánh? Vì sao?
7. Tiến trình chết sau khi trừ tiền, trước khi ghi "đã trừ". Điều gì cứu khách khỏi bị trừ hai lần?
8. Trong lúc saga chạy, người dùng mở trang đơn hàng. Nên hiện gì?

<details><summary>Đáp án gợi ý</summary>

1. Giao dịch chỉ nằm trong một database; không có `ROLLBACK` chung.
2. Bù bước 2, bù bước 1, đánh dấu đơn đã hủy.
3. Là giao dịch mới: sao kê có cả dòng trừ và dòng hoàn.
4. Giữ hàng, trừ tiền, email. Email không thu hồi được nên đứng cuối.
5. Thử lại, vì có thể bước đó đã thành công. Cần idempotency.
6. Orchestration: trình tự nằm ở một chỗ.
7. `charge` nhận ra `order_id` đã xử lý (idempotency).
8. Trạng thái trung gian như "đang xử lý", không phải "đã xác nhận".

</details>
