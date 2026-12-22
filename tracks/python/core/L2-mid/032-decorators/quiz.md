# Quiz: Decorator

Trả lời mà không mở lại bài.

1. Viết lại đoạn sau mà không dùng `@`:

   ```python
   @cache
   def load(): ...
   ```

2. Vì sao `wrapper` cần cả `*args` lẫn `**kwargs`?
3. `functools.wraps` giữ lại điều gì? Nêu một hậu quả khi thiếu nó.
4. Điền ba chỗ trống:

   ```python
   def announce(function):
       @functools.wraps(____)
       def wrapper(*args, **kwargs):
           print("calling")
           return ____
       return ____
   ```

5. Decorator có tham số có mấy lớp hàm? Mỗi lớp nhận gì?
6. Chương trình này in gì, dù không có dòng nào gọi `f`?

   ```python
   def d(function):
       print("A")
       return function

   @d
   def f():
       print("B")
   ```

7. Sau khi thêm `@timed`, mọi hàm đều trả về `None`. Lỗi có khả năng nhất nằm ở đâu?
8. Có nên đặt `functools.cache` lên hàm trả về giờ hiện tại không? Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. `def load(): ...` rồi `load = cache(load)`.
2. Để nhận tham số vị trí lẫn tham số có tên và chuyển nguyên cho hàm gốc.
3. Tên, docstring, module và chữ ký gốc. Thiếu thì traceback và tài liệu chỉ thấy `wrapper`.
4. `function`; `function(*args, **kwargs)`; `wrapper`.
5. Ba: lớp ngoài nhận tham số của decorator, lớp giữa nhận hàm, lớp trong nhận tham số của lời gọi.
6. `A`: thân decorator chạy lúc định nghĩa.
7. `wrapper` không `return` kết quả của hàm gốc.
8. Không: lần sau vẫn nhận giờ cũ. Chỉ nhớ kết quả của hàm luôn cho cùng đầu ra với cùng đầu vào.

</details>
