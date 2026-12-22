# Quiz: Chứng minh tính đúng

Trả lời mà không mở lại bài.

1. Ba câu hỏi khi chứng minh bằng bất biến vòng lặp là gì?
2. Viết bất biến cho vòng lặp tìm số lớn nhất: `best = a[0]; for x in a[1:]: best = max(best, x)`.
3. Trong `lower_bound`, vì sao gán `high = middle` mà không phải `middle - 1`?
4. Vòng lặp `while low < high` với `low = middle` (làm tròn xuống) có thể mắc lỗi gì? Cho ví dụ `low`, `high` cụ thể.
5. Kể lại lập luận hoán đổi cho bài xếp cuộc họp bằng 2–3 câu.
6. Tìm phản ví dụ gồm ba cuộc họp cho cách "chọn cuộc ngắn nhất trước".
7. Một hàm sắp xếp chỉ được test bằng "kết quả tăng dần". Hàm sai nào vẫn qua được?
8. Bạn chạy 20 000 trường hợp ngẫu nhiên, không có phản ví dụ. Được kết luận gì?

<details><summary>Đáp án gợi ý</summary>

1. Đúng trước vòng đầu? Mỗi vòng có giữ được không? Khi dừng nó cho kết quả gì (và có chắc dừng không)?
2. Trước mỗi vòng, `best` là số lớn nhất trong các số đã xét.
3. `middle` có thể chính là đáp án. Bất biến chỉ nói từ `middle` trở đi đều lớn hơn hoặc bằng `target`.
4. Lặp vô hạn: `low = 3`, `high = 4` thì `middle = 3`, `low` không đổi.
5. Lấy lịch tối ưu bất kỳ, thay cuộc đầu tiên bằng cuộc kết thúc sớm nhất. Cuộc này kết thúc không muộn hơn nên không chồng lên các cuộc sau, số cuộc giữ nguyên. Lặp lại cho phần còn lại.
6. Ví dụ `(1, 5)`, `(4, 7)`, `(6, 10)`: cuộc ngắn nhất ở giữa chặn hai cuộc kia.
7. Hàm trả về danh sách rỗng hoặc toàn số 0. Phải kiểm tra thêm rằng các phần tử giữ nguyên.
8. Chưa có bằng chứng là sai trong phạm vi đã thử. Không kết luận được là đúng với mọi đầu vào.

</details>
