# Quiz: mini-project REST

Trả lời mà không mở lại bài.

1. Việc nào thuộc controller, việc nào thuộc service?
2. Mượn sách đang có người mượn trả mã nào?
3. Vì sao service trả enum thay vì mã HTTP?
4. `switch` trên enum không có `default` lợi gì?
5. Vì sao cần `synchronized` ở `lend`?
6. Chỉ `synchronized` phần ghi có đủ không? Vì sao?
7. Dữ liệu mẫu chỉ có khi nào?
8. Khởi động lại thì sách đang mượn ra sao?

<details><summary>Đáp án gợi ý</summary>

1. HTTP ở controller; luật ở service.
2. 409.
3. Service dùng được không cần web, mã trạng thái quyết ở một chỗ.
4. Thiếu nhánh thì không biên dịch.
5. Nhiều luồng dùng chung một service.
6. Không; hai luồng cùng qua bước kiểm trước khi ai ghi. Sai thường gặp: đủ.
7. Khi profile `demo-data` bật.
8. Mất hết vì chỉ ở trong bộ nhớ.

</details>
