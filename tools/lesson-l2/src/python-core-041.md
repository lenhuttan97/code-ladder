title: Fixture và parametrize: test gọn mà vẫn đủ
+ https://docs.pytest.org/en/stable/how-to/parametrize.html
+ https://docs.pytest.org/en/stable/how-to/monkeypatch.html

# Mục tiêu

Sau bài này, người học làm được:

1. Đưa phần chuẩn bị dùng chung vào fixture, và dọn dẹp bằng `yield`.
2. Chạy một test với nhiều bộ dữ liệu bằng `parametrize`.
3. Dùng các fixture có sẵn: `tmp_path`, `monkeypatch`, `capsys`.
4. Chọn `scope` đúng để các test không ảnh hưởng nhau.

# Giải thích

Sau bài 040, bạn có hai kiểu lặp:

- Mười test đều mở đầu bằng "tạo file tạm, tạo kho, thêm Lan".
- Sáu test giống hệt nhau, chỉ khác con số.

**Fixture** lo kiểu thứ nhất. Nó là hàm chuẩn bị, đánh dấu bằng `@pytest.fixture`. Test nào cần thì **ghi tên nó làm tham số**, và pytest tự gọi rồi đưa kết quả vào. Fixture cũng xin fixture khác theo cách đó.

**`parametrize`** lo kiểu thứ hai: một hàm test, nhiều bộ dữ liệu. Mỗi bộ là một test riêng, hỏng riêng.

## Dọn dẹp

Fixture dùng `yield` thay cho `return`: phần trước chuẩn bị, phần sau dọn dẹp, và phần sau chạy cả khi test hỏng. Giống `@contextmanager` ở bài 033.

## Scope: sống bao lâu?

| `scope` | Tạo mới |
|---|---|
| `"function"` (mặc định) | cho **mỗi test** |
| `"module"` | một lần mỗi file |
| `"session"` | một lần cho cả lượt chạy |

Scope rộng thì nhanh hơn, nhưng các test dùng chung một đối tượng. Chỉ dùng cho thứ đắt tiền và không bị test sửa, như kết nối cơ sở dữ liệu.

# Ví dụ

## Ví dụ mẫu (I Do): kho tài khoản lưu ra file

`accounts.py`:

@@code accounts.py

`conftest.py` chứa fixture dùng chung cho mọi file test cùng thư mục, không cần `import`:

@@code conftest.py

`test_accounts.py`:

@@code test_accounts.py

Kết quả (`demo.sh`):

@@out demo.sh

- `tmp_path` có sẵn trong pytest: mỗi test một thư mục tạm riêng.
- `lan` xin `store`, và trong cùng một test cả hai nhận **cùng** một `store`.
- Bảng điểm test đúng **hai bên mỗi ranh giới**: 8 và 7.9, 5 và 4.9. Lỗi `>` thay vì `>=` sẽ lộ ra ngay.
- pytest viết chữ có dấu trong tên test thành mã, như `gi\u1ecfi` là `giỏi`. `pytest.param(..., id="too low")` đặt tên dễ đọc hơn.

## Vòng đời của fixture

`lifecycle/test_order.py`:

@@code lifecycle/test_order.py

Thứ tự thật sự (`lifecycle.sh`, chạy với `-s` để thấy lệnh in):

@@out lifecycle.sh

Cơ sở dữ liệu mở một lần; mỗi test có giao dịch riêng và được hủy sau đó. Đây là mẫu phổ biến để test với cơ sở dữ liệu thật mà vẫn sạch.

## Thời gian, biến môi trường, chữ in ra

`reminder.py` phụ thuộc vào giờ hiện tại và biến môi trường:

@@code reminder.py

`test_reminder.py`:

@@code test_reminder.py

- `monkeypatch` tạm thay thế rồi **tự trả lại** khi test kết thúc.
- `capsys` bắt những gì đã in.

Nếu bạn viết hàm mới, để `hour` là tham số thì còn đơn giản hơn. `monkeypatch` dành cho code khó sửa.

## Cùng làm (We Do): mật khẩu

`is_strong(password)` cần ít nhất 8 ký tự và có chữ số:

```python
@pytest.mark.____(
    ("password", "expected"),
    [
        ("matkhau1", ____),
        ("matkha1", ____),
        ("matkhaudai", ____),
        ("", ____),
    ],
)
def test_is_strong(____, ____):
    assert is_strong(password) is expected
```

Gợi ý: đếm số ký tự của hai dòng đầu. Tên tham số của hàm phải khớp với gì?

Đáp án: `parametrize`; `True`, `False` (7 ký tự), `False` (không có số), `False`; `password, expected`.

## Tự làm (You Do)

1. Viết fixture `csv_file` tạo một file CSV ba dòng trong `tmp_path`, và hai test dùng nó.
2. Viết fixture `working_directory` chuyển vào `tmp_path` rồi trả lại thư mục cũ sau khi test xong. Dùng `yield`, sau đó thử lại bằng `monkeypatch.chdir`.
3. Đặt hai `parametrize` chồng lên nhau, một cái có 3 giá trị, một cái có 2. Có mấy test?

Gợi ý bài 2: `monkeypatch.chdir(tmp_path)` làm cả hai việc trong một dòng. Bài 3: 6, mọi cặp kết hợp.

# Lỗi hay gặp

`misconceptions/test_shared.py`:

@@code misconceptions/test_shared.py

@@out misconceptions.sh

1. **Scope rộng với dữ liệu bị sửa.** `test_starts_empty` hỏng vì `test_add` đã bỏ trà vào cùng một giỏ. Chạy riêng thì nó lại đạt.
2. **Quên ghi fixture làm tham số.** `user` trong test đó là chính **hàm** fixture, không phải dữ liệu.
3. **Gọi fixture như hàm: `store()`.** pytest báo lỗi. Fixture chỉ được xin qua tham số.
4. **Fixture làm quá nhiều việc.** Đọc test mà không biết dữ liệu từ đâu ra. Dữ liệu quan trọng cho kết quả nên nằm ngay trong test.
5. **Cho cả `if` vào test có `parametrize`.** Test có logic riêng thì ai kiểm tra nó? Tách thành hai test.

# Tóm tắt

- Fixture chuẩn bị, `yield` rồi dọn dẹp; xin bằng tên tham số.
- `conftest.py` để dùng chung, không cần `import`.
- `parametrize` biến một bảng dữ liệu thành nhiều test độc lập.
- `tmp_path`, `monkeypatch`, `capsys` có sẵn.
- Giữ `scope` mặc định, trừ khi thứ đó đắt và không bị sửa.

Bài tiếp theo: `042-logging`, để chương trình kể lại nó đã làm gì.
=====QUIZ
# Quiz: Fixture và parametrize

Trả lời mà không mở lại bài.

1. Test nhận một fixture bằng cách nào? Có cần `import` fixture trong `conftest.py` không?
2. Viết fixture mở kết nối SQLite trong bộ nhớ và đóng lại sau test.
3. Hàm `shipping(total)` miễn phí từ 200 000. Viết `parametrize` cho ranh giới đó.
4. Bốn bộ dữ liệu trong `parametrize`, bộ thứ hai hỏng. Ba bộ còn lại có chạy không? So với viết vòng `for` trong một test.
5. `scope="module"` nhanh hơn. Vì sao không dùng cho mọi fixture?
6. Test một hàm đọc `os.environ["API_KEY"]` mà không làm ảnh hưởng test khác.
7. Test chạy riêng thì đạt, chạy cả bộ thì hỏng. Nghi ngờ gì trước?
8. `conftest.py` có 30 fixture gọi lẫn nhau. Vấn đề là gì?

<details><summary>Đáp án gợi ý</summary>

1. Ghi tên fixture làm tham số. Không cần `import`.
2. `@pytest.fixture` `def conn(): c = sqlite3.connect(":memory:"); yield c; c.close()`.
3. `@pytest.mark.parametrize(("total", "fee"), [(199_999, 30_000), (200_000, 0)])`.
4. Có, mỗi bộ là một test. Vòng `for` dừng ở lỗi đầu tiên và không cho biết các bộ sau.
5. Các test dùng chung một đối tượng nên ảnh hưởng nhau khi có test sửa nó.
6. `monkeypatch.setenv("API_KEY", "test")`.
7. Trạng thái dùng chung: fixture scope rộng, biến toàn cục, file cố định.
8. Khó biết dữ liệu của một test đến từ đâu; sửa một chỗ hỏng nhiều test.

</details>
