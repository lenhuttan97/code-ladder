title: pytest cơ bản: để máy kiểm tra code giúp bạn

# Mục tiêu

Sau bài này, người học làm được:

1. Viết test bằng hàm `test_...` và `assert`, chạy bằng `pytest`.
2. Đọc báo cáo khi test hỏng để biết giá trị nào sai.
3. Kiểm tra rằng một hàm ném đúng lỗi.
4. Chọn trường hợp đáng test, gồm cả biên và lỗi.

# Giải thích

Bạn sửa một hàm rồi chạy thử bằng tay vài lần. Tuần sau sửa tiếp, và quên thử lại trường hợp cũ. **Test tự động** là những lần chạy thử đó, viết thành code và chạy lại được trong một giây.

Các bài trước dùng `unittest` có sẵn trong Python. **pytest** là thư viện phổ biến nhất hiện nay, viết gọn hơn: không cần class, chỉ cần `assert`.

## pytest tìm test thế nào?

- File tên `test_*.py`.
- Bên trong, các hàm tên `test_*`.

Không đúng tên thì pytest **bỏ qua mà không báo gì**.

## Ba phần của một test

1. **Chuẩn bị**: tạo dữ liệu.
2. **Làm**: gọi đúng một việc.
3. **Kiểm tra**: `assert` kết quả.

Tên test là một câu nói điều được mong đợi: `test_rejects_non_positive_price`. Khi nó hỏng, chỉ đọc tên cũng biết cái gì hỏng.

## Test cái gì?

Với mỗi hàm, tự hỏi: trường hợp thường, trường hợp **biên** (rỗng, 0, một phần tử, bằng nhau), và đầu vào **sai**.

# Ví dụ

Cài đặt: `uv add --dev pytest`, hoặc `pip install -r requirements.txt`.

## Ví dụ mẫu (I Do): giỏ hàng

`cart.py`:

@@code cart.py

`test_cart.py`:

@@code test_cart.py

- `pytest.raises` đạt khi khối bên trong ném đúng loại lỗi. `match` kiểm tra thêm thông điệp.
- Sau khi bị từ chối, giỏ vẫn phải bằng 0. Dòng đó bắt được lỗi "báo lỗi nhưng vẫn thêm vào".
- `0.1 + 0.2` không đúng bằng `0.3`, nên dùng `pytest.approx`.

Chạy thử (`demo.sh`):

@@out demo.sh

`-v` hiện tên từng test, `-q` hiện gọn, `-k` lọc theo tên. Thêm `-x` để dừng ở lỗi đầu tiên, và `--lf` để chỉ chạy lại các test vừa hỏng.

## Khi test hỏng

Thư mục `failing/` có hai test hỏng thật:

@@code failing/test_failures.py

@@out failures.sh

Cách đọc:

- Dòng `>` là dòng hỏng; các dòng `E` giải thích vì sao.
- `assert 190 == 180`: hàm trả về 190, và `where 190 = apply_discount(200, 10)` cho biết nó đến từ đâu. Hàm đang trừ 10 đồng thay vì 10 phần trăm.
- Với `dict`, pytest chỉ ra đúng khóa khác nhau.

## Cùng làm (We Do): từ dài nhất

`longest(words)` trả về từ dài nhất, nhiều từ bằng nhau thì lấy từ đầu tiên, danh sách rỗng thì ném `ValueError`:

```python
def test_longest_returns_first_when_tied():
    assert longest(["an", "bình", "dung"]) == ____


def test_longest_needs_words():
    with ____(____):
        longest([])
```

Gợi ý: `"bình"` và `"dung"` dài mấy chữ?

Đáp án: `"bình"`; `pytest.raises(ValueError)`.

## Tự làm (You Do)

1. Viết **test trước** cho `slug(title)`: `"Học Python"` thành `"học-python"`. Nghĩ thêm trường hợp thừa khoảng trắng. Rồi mới viết hàm.
2. Viết đủ test cho `longest` ở trên.
3. Cố ý sửa sai một dòng trong `cart.py`. Có test nào hỏng không? Nếu không, còn thiếu test gì?

`test_word_tools.py`, kiểm tra các hàm trong `word_tools.py`:

@@code test_word_tools.py

Bài 3 là cách rẻ nhất để kiểm tra chính bộ test của bạn.

# Lỗi hay gặp

`misconceptions/test_wrong.py` có ba "test" đều sai, và không cái nào hỏng:

@@code misconceptions/test_wrong.py

@@out misconceptions.sh

1. **Tên không bắt đầu bằng `test_`.** `check_email` không hề được chạy: chỉ có 2 test, không phải 3.
2. **`return` thay vì `assert`.** pytest chỉ cảnh báo, test vẫn đạt.
3. **Nhét quá nhiều vào khối `raises`.** Dòng `int("x")` đã ném lỗi, nên `assert` phía sau không bao giờ chạy. Chỉ để đúng dòng được mong đợi sẽ lỗi.
4. **So số thực bằng `==`.** Dùng `pytest.approx`.
5. **`ModuleNotFoundError` khi chạy `pytest`.** Đứng ở thư mục gốc của dự án và chạy `python -m pytest`, nó thêm thư mục hiện tại vào đường tìm module.

# Tóm tắt

- File `test_*.py`, hàm `test_*`, kiểm tra bằng `assert`.
- Chuẩn bị, làm một việc, kiểm tra.
- `pytest.raises` cho lỗi, `pytest.approx` cho số thực.
- Báo cáo cho biết giá trị thật và nó đến từ đâu.
- Một test chưa từng hỏng thì chưa chắc đã kiểm tra được gì.

Bài tiếp theo: `041-fixtures-and-parametrize`, bớt lặp lại giữa các test.
=====QUIZ
# Quiz: pytest cơ bản

Trả lời mà không mở lại bài.

1. pytest chạy những hàm nào trong những file nào?
2. Viết test cho `is_even(n)` với một trường hợp đúng, một trường hợp sai, và số 0.
3. Báo cáo ghi `assert 95 == 90` và `where 95 = total([50, 45])`. Bạn biết được gì?
4. Viết test kiểm tra `withdraw(-1)` ném `ValueError`, và số dư không đổi.
5. Vì sao test này vô dụng?

   ```python
   def test_total():
       total([1, 2]) == 3
   ```

6. `assert 0.1 + 0.2 == 0.3` hỏng. Sửa thế nào?
7. Lệnh nào chỉ chạy các test có chữ "login"? Lệnh nào chỉ chạy lại test vừa hỏng?
8. Hàm chia đều tiền cho n người. Kể bốn trường hợp nên test.

<details><summary>Đáp án gợi ý</summary>

1. Hàm `test_*` trong file `test_*.py`.
2. `assert is_even(4)`, `assert not is_even(3)`, `assert is_even(0)`.
3. Hàm trả về 95 trong khi test mong 90; với đầu vào `[50, 45]` thì chính test có thể viết sai.
4. `with pytest.raises(ValueError): account.withdraw(-1)`, rồi `assert account.balance == 100`.
5. Thiếu `assert`: kết quả so sánh bị bỏ đi, test luôn đạt.
6. `assert 0.1 + 0.2 == pytest.approx(0.3)`.
7. `pytest -k login`; `pytest --lf`.
8. Chia hết; chia có dư; n bằng 1; n bằng 0 hoặc âm.

</details>
