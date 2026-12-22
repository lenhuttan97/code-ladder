# Quiz: Gọi song song

Trả lời mà không mở lại bài.

1. 30 lời gọi, mỗi lời 0,1 giây, `limit=10`. Ước lượng tổng thời gian.
2. Semaphore làm gì khi mọi vé đã được lấy?
3. Vì sao phải lấy vé **trước** khi bấm giờ?
4. Lỗi nào nên thử lại: `TimeoutError`, `KeyError`, `ConnectionError`? Vì sao?
5. "Trừ 100 000 đồng của khách" bị quá thời gian. Có nên tự động gọi lại không?
6. `_fetch` trả về `Result` có lỗi thay vì ném lỗi. Điều này giúp gì cho `gather`?
7. Test chỉ kiểm tra `busiest <= 3`. Nó bỏ sót lỗi nào?
8. Vì sao thời gian chờ giữa các lần thử nên tăng dần?

<details><summary>Đáp án gợi ý</summary>

1. 3 lượt, khoảng 0,3 giây.
2. Bắt tác vụ mới đợi tới khi có tác vụ trả vé; event loop vẫn chạy việc khác.
3. Nếu không, thời gian xếp hàng bị tính vào giới hạn, và tác vụ hết giờ dù API không chậm.
4. `TimeoutError` và `ConnectionError`: tạm thời. `KeyError` là lỗi trong code, thử lại vẫn vậy.
5. Không, trừ khi thao tác có mã chống trùng: lần đầu có thể đã trừ rồi.
6. Một trang hỏng không làm mất kết quả của các trang khác.
7. Code vô tình chạy lần lượt (`busiest` bằng 1) vẫn qua test.
8. Cho máy chủ thời gian hồi phục, tránh dồn thêm tải lúc nó đang yếu.

</details>
