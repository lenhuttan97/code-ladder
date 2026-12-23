# Quiz: trang giới thiệu

Trả lời mà không mở lại bài.

1. Vì sao `createApp` không gọi `listen`?
2. Khi nào biết mã trạng thái cuối cùng?
3. Middleware log đặt ở đâu để thấy cả file tĩnh?
4. `listen(0)` làm gì?
5. `pages["constructor"]` trên object thường cho gì?
6. 301 khác 404 thế nào?
7. Test cần đóng gì sau khi chạy?
8. Vì sao truyền `log` vào `createApp`?

<details><summary>Đáp án gợi ý</summary>

1. Để test và file chạy dùng chung mà không mở cổng cố định.
2. Sự kiện `finish`.
3. Trước `express.static`.
4. Chọn cổng trống.
5. Một hàm kế thừa, không phải `undefined`. Sai thường gặp: `undefined`.
6. 301 báo đã chuyển chỗ, 404 là không có.
7. Server và các kết nối.
8. Để test bắt được dòng log.

</details>
