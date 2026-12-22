# Quiz: Iterator và generator

Trả lời mà không mở lại bài.

1. Iterable và iterator khác nhau thế nào? `list` là loại nào?
2. Viết lại `for x in items: print(x)` bằng `iter`, `next`, `while` và `try`.
3. Gọi một hàm có `yield` thì thân hàm chạy tới đâu?
4. Đoán kết quả:

   ```python
   g = (n for n in [1, 2, 3])
   print(next(g))
   print(list(g))
   print(list(g))
   ```

5. Đếm số dòng có chữ `ERROR` trong file 10 GB. Viết một biểu thức không nạp cả file vào RAM.
6. Vì sao `len(generator)` không chạy được?
7. Hàm sau kiểm tra tham số, nhưng gọi `read(None)` lại không báo lỗi ngay. Vì sao?

   ```python
   def read(path):
       if path is None:
           raise ValueError("no path")
       for line in open(path):
           yield line
   ```

8. Khi nào nên chọn `list` thay vì generator? Nêu hai tình huống.

<details><summary>Đáp án gợi ý</summary>

1. Iterable tạo ra được iterator; iterator nhớ vị trí và trả phần tử kế tiếp. `list` là iterable.
2. `it = iter(items)`; `while True:` thử `x = next(it)`, bắt `StopIteration` thì `break`, rồi `print(x)`.
3. Chưa chạy dòng nào; chỉ chạy khi có `next`.
4. `1`, `[2, 3]`, `[]`.
5. `sum(1 for line in file if "ERROR" in line)`, với `file` là file đang mở.
6. Nó không biết còn bao nhiêu phần tử cho tới khi chạy hết.
7. Có `yield` nên cả thân hàm, kể cả đoạn kiểm tra, chỉ chạy ở lần `next` đầu tiên.
8. Cần lặp nhiều lần, cần chỉ số hoặc `len`, cần sắp xếp; hoặc dữ liệu nhỏ.

</details>
