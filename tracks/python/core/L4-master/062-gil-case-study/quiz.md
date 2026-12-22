# Quiz: Thread, process hay async

Trả lời mà không mở lại bài.

1. Câu hỏi đầu tiên cần trả lời trước khi chọn cách chạy song song là gì?
2. Phân tích 100 file log bằng Python thuần, mỗi file 2 giây, máy 8 nhân. Chọn gì? Thời gian tốt nhất khoảng bao nhiêu?
3. Vì sao thread tăng tốc được `hashlib` mà không tăng tốc được vòng lặp Python?
4. Theo dõi 5000 kết nối, phần lớn thời gian im lặng. Chọn gì, vì sao không dùng 5000 thread?
5. Endpoint async gọi `time.sleep(2)`. Điều gì xảy ra với những người dùng khác? Nêu một cách sửa.
6. Process pool chậm hơn vòng lặp thường. Nêu lý do và cách sửa.
7. Máy 4 nhân, mỗi yêu cầu cần 0,5 giây CPU. Có cách viết code nào phục vụ được 20 yêu cầu mỗi giây không?
8. Hai lần đo cho 0,21 s và 0,23 s. Kết luận được cách nào nhanh hơn chưa?

<details><summary>Đáp án gợi ý</summary>

1. Chương trình đang bận tính hay đang chờ? Nếu tính thì bằng Python thuần hay trong thư viện C?
2. Process pool 8 tiến trình; khoảng 200 ÷ 8 = 25 giây cộng phí khởi động.
3. `hashlib` nhả GIL khi băm khối lớn. Vòng lặp Python phải giữ GIL để chạy.
4. Async. Mỗi thread tốn bộ nhớ và chi phí chuyển đổi, trong khi hầu hết chỉ ngồi chờ.
5. Mọi người cùng đứng 2 giây vì event loop bị chặn. Dùng `await asyncio.sleep`, thư viện async, hoặc `asyncio.to_thread`.
6. Việc quá nhỏ so với phí đóng gói và gửi dữ liệu. Tăng `chunksize`, gộp việc, hoặc bỏ pool.
7. Không. Trần là 4 ÷ 0,5 = 8 yêu cầu mỗi giây. Phải giảm CPU mỗi yêu cầu hoặc thêm máy.
8. Chưa. Chênh lệch nằm trong mức nhiễu; đo nhiều lần rồi so.

</details>
