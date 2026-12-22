# Quiz: Thread

Trả lời mà không mở lại bài.

1. Việc nào nên dùng thread: tải 50 trang web, tính 50 số nguyên tố lớn? Vì sao?
2. GIL là gì? Nó có ngăn race condition không?
3. Kho có 5. Hai thread cùng chạy `stock = stock - 1`. Kể một thứ tự chạy cho kết quả 4.
4. Quên `join()` thì có thể thấy gì?
5. Tìm lỗi, dù mỗi phương thức đều có khóa bên trong:

   ```python
   if stock.quantity >= 3:
       stock.buy(3)
   ```

6. Vì sao dùng vài thread cùng một `Queue` thay vì mỗi việc một thread?
7. Hàm chạy trong thread ném `ValueError`. Chương trình chính có dừng không? Làm sao biết có lỗi?
8. Vì sao `Counter.snapshot()` trả bản sao?
9. Muốn dừng một thread đang ngủ 30 giây ngay lập tức thì dùng gì thay `time.sleep`?

<details><summary>Đáp án gợi ý</summary>

1. Tải trang web: phần lớn là chờ. Tính số nguyên tố thì GIL chỉ cho một thread chạy mỗi lúc.
2. Khóa chỉ cho một thread chạy mã Python mỗi lúc. Không ngăn được, vì thread có thể bị chuyển giữa đọc và ghi.
3. A đọc 5, B đọc 5, A ghi 4, B ghi 4.
4. Kết quả thiếu, vì thread chính đọc trước khi các thread xong.
5. Giữa hai lời gọi, thread khác có thể mua mất. Gộp vào `buy` và xem giá trị trả về.
6. Mỗi thread tốn bộ nhớ và công chuyển đổi; hàng đợi giới hạn số việc chạy cùng lúc.
7. Không. Bắt lỗi trong thread và cất lại, hoặc dùng `Future`.
8. Người nhận sẽ đọc ngoài vùng khóa; trả bản gốc thì bị sửa trong lúc đọc.
9. `threading.Event` với `wait(30)`.

</details>
