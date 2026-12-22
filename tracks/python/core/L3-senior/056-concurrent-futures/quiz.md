# Quiz: concurrent.futures

Trả lời mà không mở lại bài.

1. `submit` trả về gì, và khi nào?
2. Việc trong pool ném lỗi. Lỗi xuất hiện ở đâu và lúc nào?
3. Khi nào dùng `map`, khi nào dùng `submit` với `as_completed`?
4. Vì sao hay tạo từ điển `{future: job}`?
5. Đoạn sau chạy song song không? `for url in urls: print(pool.submit(get, url).result())`
6. `future.result(timeout=1)` ném `TimeoutError`. Công việc bên trong đang thế nào?
7. `cancel()` trả `False` nghĩa là gì?
8. Đổi `ThreadPoolExecutor` sang `ProcessPoolExecutor` thì phải kiểm tra những gì?
9. Vì sao một việc trong pool không nên chờ việc khác của cùng pool?

<details><summary>Đáp án gợi ý</summary>

1. Một `Future`, ngay lập tức, trước khi việc xong.
2. Cất trong `Future`; ném lại khi gọi `result()`. Không gọi thì im lặng.
3. `map` khi mọi việc đều phải thành công và cần đúng thứ tự. `as_completed` khi muốn xử lý riêng từng lỗi hoặc dùng kết quả sớm.
4. Để biết phiếu hẹn nào thuộc việc nào, nhất là khi lỗi.
5. Không: chờ xong từng việc mới gửi việc sau.
6. Vẫn chạy. Chỉ có bạn thôi chờ.
7. Việc đã bắt đầu hoặc đã xong nên không hủy được.
8. Hàm ở cấp module, dữ liệu pickle được, có `if __name__ == "__main__"`, không dựa vào biến chung.
9. Nếu mọi thread đều đang chờ thì không còn ai làm việc được chờ: đứng im mãi.

</details>
