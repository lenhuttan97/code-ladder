# Quiz: Tham lam

Trả lời mà không mở lại bài.

1. Tham lam và quy hoạch động khác nhau ở đâu? Khi nào tham lam sai?
2. Bộ xu nào khiến "lấy xu lớn nhất trước" cho kết quả không tối ưu? Đưa một ví dụ.
3. Trong Maximum Subarray, vì sao bỏ đoạn có tổng âm là an toàn?
4. Tính `max_subarray([-2, -5])`. Vì sao không phải 0?
5. Trong Jump Game II, `current_end` và `farthest` có ý nghĩa gì?
6. Gas Station: hết xăng khi đi từ trạm 2 tới trạm 6. Trạm thử tiếp theo là trạm nào? Vì sao bỏ qua các trạm ở giữa?
7. Partition Labels với `"abac"`: các đoạn dài bao nhiêu?
8. Bạn có một ý tưởng tham lam nhưng chưa chứng minh được. Nêu cách kiểm tra nhanh.

<details><summary>Đáp án gợi ý</summary>

1. Tham lam chỉ theo một lựa chọn mỗi bước. Sai khi lựa chọn tốt trước mắt làm mất lựa chọn tốt hơn về sau.
2. `[1, 3, 4]` với số tiền 6.
3. Nối thêm một tổng âm luôn làm mọi đoạn phía sau nhỏ đi.
4. -2: đoạn phải có ít nhất một phần tử.
5. `current_end`: chỗ xa nhất tới được với số lần nhảy hiện tại. `farthest`: xa nhất nếu nhảy thêm một lần.
6. Trạm 6. Tới trạm giữa với lượng xăng không âm mà vẫn hết, nên bắt đầu ở đó với bình rỗng cũng hết.
7. `[3, 1]`.
8. Viết bản vét cạn, so trên vài trăm đầu vào nhỏ ngẫu nhiên, tìm phản ví dụ.

</details>
