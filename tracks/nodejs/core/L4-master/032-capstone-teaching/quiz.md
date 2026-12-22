# Quiz: Dạy event loop

Trả lời mà không mở lại bài.

1. Ba việc, mỗi việc chờ 0,3 giây, chạy bằng `Promise.all`. Bao lâu? Nếu mỗi việc tính 0,3 giây thì sao?
2. Vì sao hai ví dụ đối chứng chỉ nên khác nhau một chỗ?
3. Hình ảnh đầu bếp hết đúng ở chỗ nào? Nêu một chỗ.
4. Sửa câu "Node.js là đơn luồng" cho chính xác.
5. Vì sao `await null` trong vòng lặp không giúp các yêu cầu mạng được phục vụ?
6. Người nghe hỏi về sáu pha của event loop trong bài nhập môn. Bạn xử lý thế nào?
7. Chia nhỏ phép tính bằng `setImmediate`: tổng thời gian có giảm không? Vậy được gì?
8. Viết một câu hỏi kiểm tra cho thấy người nghe hiểu "chặn event loop".

<details><summary>Đáp án gợi ý</summary>

1. Khoảng 0,3 giây; khoảng 0,9 giây.
2. Để khác biệt trong kết quả chỉ có một nguyên nhân có thể.
3. Ví dụ: đầu bếp dừng dao giữa chừng được, còn một đoạn JavaScript thì chạy tới hết.
4. Mã JavaScript của ứng dụng chạy trên một thread chính; Node.js có thread pool và worker thread.
5. Hàng chờ của promise được phục vụ hết trước khi event loop quay lại xử lý mạng và timer.
6. Trả lời một câu ngắn, hẹn phần chi tiết ở bài khác, quay lại câu hỏi chính.
7. Không giảm, có khi tăng chút ít. Được cái những người khác không phải chờ tới hết.
8. Ví dụ: "Endpoint tính 4 giây đang chạy, người khác mở trang chủ thì bao lâu mới thấy, vì sao?"

</details>
