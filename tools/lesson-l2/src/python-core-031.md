title: Iterator và generator: làm từng phần tử một

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vòng `for` làm gì bên trong, dùng `iter` và `next`.
2. Viết một lớp iterator với `__iter__` và `__next__`.
3. Viết hàm generator bằng `yield` và generator expression.
4. Dùng generator để xử lý dữ liệu lớn mà không nạp hết vào RAM.

# Giải thích

Bài 030 tạo ra cả danh sách rồi mới dùng. Với một file 10 GB, cách đó hết RAM. Bài này xử lý từng phần tử: lấy một cái, dùng, rồi lấy cái kế tiếp.

## Vòng `for` thật ra làm gì

- **Iterable** là thứ lặp được: `list`, `str`, `dict`, file. Gọi `iter(...)` lên nó thì có một iterator.
- **Iterator** là thứ nhớ đang ở đâu. Gọi `next(...)` thì nó trả phần tử kế tiếp, hoặc ném `StopIteration` khi hết.

`protocol.py` làm bằng tay điều mà `for` làm tự động:

@@code protocol.py

@@out protocol.py

Danh sách giống cuốn sách, còn iterator giống cái đánh dấu trang. Nhiều đánh dấu trang có thể cùng nằm trong một cuốn sách, và mỗi cái chỉ đi tới.

## Generator: để Python viết iterator giúp bạn

Hàm có `yield` là **hàm generator**. Gọi nó **không** chạy thân hàm; nó trả về một generator. Mỗi lần `next`, thân hàm chạy tới `yield` kế tiếp, đưa ra
giá trị rồi **dừng lại tại đó**, giữ nguyên các biến.

**Generator expression** là comprehension trong ngoặc tròn: `(n * n for n in nums)`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Cùng một iterator, hai cách viết

@@code countdown.py

Kết quả của `countdown.py`:

@@out countdown.py

Lớp phải tự nhớ trạng thái và tự ném `StopIteration`. Hàm generator chỉ cần viết như vòng lặp bình thường; hết hàm là hết phần tử. Khi không cần thêm phương
thức nào khác, hãy chọn generator.

### Thấy sự "lười"

@@code lazy.py

Kết quả của `lazy.py`:

@@out lazy.py

Dòng `reading line 1` chỉ xuất hiện **sau** "ask for one line". Nếu ngừng hỏi, các dòng sau không bao giờ được đọc.

### Khác biệt về bộ nhớ

@@code memory.py

Kết quả của `memory.py`:

@@out memory.py

Generator chỉ nhớ công thức và vị trí hiện tại, nên nhỏ như nhau dù có một triệu hay một tỷ phần tử.

## Cùng làm (We Do): chia thành lô

Gửi dữ liệu lên server theo lô `size` phần tử. `items` có thể rất lớn nên không được đổi thành `list`:

```python
def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if ____:
            ____ batch
            batch = ____
    if ____:
        yield batch
```

Gợi ý: với 7 phần tử và lô 3, phần tử thứ 7 được trả ra ở dòng nào?

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

`batch = []` tạo danh sách **mới**. Nếu viết `batch.clear()`, các lô đã trả ra cũng bị xóa theo, vì chúng là cùng một đối tượng. Từ Python 3.12, `itertools.batched`
có sẵn việc này và trả về các tuple.

## Tự làm (You Do)

1. `evens()`: sinh số chẵn từ 0, không bao giờ dừng. Lấy 4 số đầu bằng cách nào mà chương trình không treo?
2. `flatten(items)`: trải phẳng danh sách lồng nhau sâu bất kỳ. Gợi ý: `yield from` trả ra mọi phần tử của một iterable khác.
3. Lớp `Playlist` lặp được **nhiều lần**. Vì sao `__iter__` không nên trả về `self`?

Lời giải (`you_do.py`, kiểm tra bằng `test_you_do.py`):

@@code you_do.py

Bài 3: mỗi lần gọi, `__iter__` có `yield` tạo ra một generator **mới**, nên lần lặp nào cũng bắt đầu từ đầu.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **Dùng generator hai lần.** Lần thứ hai nó đã cạn, và `sum` trả về 0 mà không báo lỗi. Cần dùng lại thì đổi sang `list`, hoặc gọi hàm generator lần nữa.
2. **Truy cập theo chỉ số.** Generator không biết trước phần tử thứ `i`. Dùng `itertools.islice` hoặc đổi sang `list`.
3. **Tưởng lỗi xảy ra lúc gọi hàm.** Thân hàm chưa chạy khi gọi, nên việc kiểm tra tham số bị trì hoãn tới lần `next` đầu tiên. Cần báo lỗi ngay thì kiểm tra trong một
   hàm thường, rồi hàm đó trả về generator.

# Tóm tắt

- `for` gọi `iter` một lần, rồi `next` tới khi gặp `StopIteration`.
- Hàm có `yield` trả về generator; thân hàm chạy từng đoạn khi được hỏi.
- Generator dùng ít bộ nhớ, và xử lý được dãy vô hạn.
- Generator chỉ đi một lượt, không có chỉ số, không có `len`.

Bài tiếp theo: `032-decorators`, thêm hành vi cho hàm mà không sửa thân hàm.
=====QUIZ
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
