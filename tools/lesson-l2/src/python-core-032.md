title: Decorator: bọc thêm hành vi quanh một hàm
+ https://docs.python.org/3/glossary.html#term-decorator

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích `@ten_decorator` tương đương với câu lệnh gán nào.
2. Viết decorator dùng được cho hàm có tham số bất kỳ và giữ nguyên giá trị trả về.
3. Dùng `functools.wraps` và nói rõ nó giữ lại điều gì.
4. Viết decorator nhận tham số, như `@retry(times=3)`.

# Giải thích

Bài 014 cho thấy hàm bên trong nhớ được biến của hàm bên ngoài (closure). Decorator chính là closure dùng cho một mục đích cụ thể.

Vấn đề: bạn muốn ghi log mỗi khi mười hàm được gọi. Chép hai dòng `print` vào cả mười hàm thì phải sửa mười chỗ, và trộn việc ghi log với việc chính của hàm.

## Hàm cũng là một giá trị

Hàm có thể truyền vào hàm khác và được trả về như số hay chuỗi (`function_as_value.py`):

@@code function_as_value.py

@@out function_as_value.py

`twice` nhận một hàm và trả về **một hàm mới** bọc quanh nó. Đó đã là decorator.

## Cú pháp `@`

```python
@logged
def add_tax(price): ...
```

giống hệt:

```python
def add_tax(price): ...
add_tax = logged(add_tax)
```

Từ lúc đó, tên `add_tax` trỏ tới hàm bọc. Mọi nơi gọi `add_tax` tự động có thêm hành vi mới mà không phải sửa gì.

# Ví dụ

## Ví dụ mẫu (I Do): ghi log

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

Lý do của từng phần:

- `*args, **kwargs` nhận mọi kiểu gọi và chuyển nguyên vẹn sang hàm gốc, nên một decorator dùng được cho mọi hàm.
- `return result` ở cuối: quên dòng này thì hàm nào được bọc cũng trả về `None`.
- `functools.wraps` chép tên, docstring và các thông tin khác của hàm gốc sang `wrapper`. Thiếu nó, traceback và công cụ tài liệu chỉ thấy tên `wrapper`.

## Decorator có tham số

`@retry(times=3)` có thêm một lớp hàm (`with_argument.py`):

@@code with_argument.py

@@out with_argument.py

Đọc từ ngoài vào trong: `retry(times=3)` chạy trước và trả về `decorator`; `decorator` nhận hàm `fetch`; `wrapper` chạy mỗi lần gọi. Lần cuối vẫn lỗi thì `raise` lại,
để nơi gọi biết là đã thất bại. Chỉ bắt `ConnectionError`: thử lại một lỗi lập trình thì không ích gì.

## Cùng làm (We Do): đo thời gian

Điền chỗ trống sao cho thời gian được ghi **kể cả khi** hàm ném lỗi:

```python
def timed(function):
    @____
    def wrapper(____):
        start = time.perf_counter()
        try:
            ____ function(*args, **kwargs)
        ____:
            wrapper.last_seconds = time.perf_counter() - start
    return ____
```

Gợi ý: khối nào của `try` luôn chạy, dù có `return` hay có lỗi? Dòng cuối trả về hàm, hay kết quả của hàm?

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `count_calls`: đếm số lần hàm được gọi, đọc qua `ham.calls`.
2. `require_positive`: ném `ValueError` nếu có tham số nào không dương.
3. `default_on_error(error_type, default)`: trả về `default` khi hàm ném đúng loại lỗi đó. Có mấy lớp hàm?
4. Tính `fibonacci(80)` bằng đệ quy. Decorator nào trong `functools` làm nó chạy tức thì?

@@code you_do.py

`functools.cache` nhớ kết quả theo tham số. Chỉ dùng nó cho hàm mà cùng đầu vào luôn cho cùng kết quả, và tham số phải băm được.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **Quên trả về kết quả**: `add(2, 3)` thành `None`.
2. **Quên `functools.wraps`**: tên hàm thành `wrapper`.
3. **Tưởng decorator chạy khi gọi hàm.** Dòng `decorating never_called` được in dù hàm đó không bao giờ được gọi: thân decorator chạy ngay lúc **định nghĩa** hàm. Chỉ
   `wrapper` mới chạy khi gọi.
4. **Quên ngoặc ở decorator có tham số**: viết `@retry` thay vì `@retry(times=3)`. Khi đó `times` nhận chính hàm `fetch`, và gọi `fetch(...)` trả về một hàm chứ không phải
   kết quả.

# Tóm tắt

- Decorator nhận một hàm và trả về hàm mới; `@d` là cách viết gọn của `f = d(f)`.
- Khuôn chuẩn: `functools.wraps`, `*args, **kwargs`, và `return` kết quả.
- Có tham số thì thêm một lớp hàm bên ngoài.
- Thân decorator chạy lúc định nghĩa, `wrapper` chạy lúc gọi.

Bài tiếp theo: `033-context-managers`, bọc một **khối lệnh** thay vì một hàm.
=====QUIZ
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
