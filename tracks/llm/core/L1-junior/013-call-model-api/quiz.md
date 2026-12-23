# Quiz: Gọi API mô hình

Trả lời mà không mở lại bài.

1. Kể ba tham số bắt buộc của một request.
2. Vì sao lượt hỏi thứ 10 tốn nhiều token vào hơn lượt thứ 1?
3. Một đồng nghiệp viết `response.content[0].text`. Khi nào đoạn này sai?
4. `stop_reason` là `max_tokens` thì câu trả lời ra sao?
5. Viết hai việc không được làm với khóa API.
6. Sau `misconception_no_history.py`, sửa hai dòng nào để mô hình thấy tên An?
7. Điền: câu trả lời cũ được lưu lại với `role` là ____ và `content` là ____.
8. Server giả trong bài chứng minh được điều gì, và không chứng minh được điều gì?

<details><summary>Đáp án gợi ý</summary>

1. `model`, `max_tokens`, `messages`. Hay quên: `max_tokens`.
2. Mỗi request gửi lại toàn bộ lịch sử. Sai thường gặp: "vì mô hình đã mệt" hoặc "vì server lưu lịch sử".
3. Khi khối đầu không phải `text`, ví dụ `thinking` hay `tool_use`.
4. Bị cắt giữa chừng; cần tăng trần hoặc yêu cầu ngắn hơn.
5. Viết vào code, commit, in ra log, gửi qua chat (nêu hai trong số đó).
6. Giữ một danh sách `messages` ngoài vòng lặp, và `append` cả câu hỏi lẫn `response.content` trước lượt sau.
7. `assistant`; nguyên `response.content`.
8. Chứng minh code gửi và đọc đúng định dạng. Không cho biết mô hình thật trả lời hay đến đâu.

</details>
