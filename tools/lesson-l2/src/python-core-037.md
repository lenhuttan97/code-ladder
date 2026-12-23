title: Mini-project: đọc file log lớn bằng dây chuyền generator
+ https://docs.python.org/3/library/tracemalloc.html

# Mục tiêu

Sau bài này, người học làm được:

1. Chia một bài xử lý dữ liệu thành các bước đọc, phân tích, tổng hợp.
2. Nối các bước bằng generator để bộ nhớ không tăng theo kích thước file.
3. Xử lý dòng hỏng mà không dừng chương trình và không giấu chúng đi.
4. Viết test cho từng bước mà không cần file thật.

# Giải thích

Dự án này ghép generator (031), context manager (033) và regex (036). Đầu vào là log truy cập:

```text
2026-03-01T09:30:00 POST /api/pay 503 840ms
```

Yêu cầu: đếm số dòng, số lỗi 5xx theo từng giờ, và yêu cầu chậm nhất. File có thể lớn hơn RAM, và có vài dòng hỏng.

## Dây chuyền

```text
file ──> read_lines ──> parse ──> summarise ──> Report
         từng dòng      dict      cộng dồn
```

Mỗi trạm chỉ nhận **một** phần tử, xử lý, rồi chuyển đi. Không trạm nào giữ cả file. Trạm cuối kéo dữ liệu: `summarise` hỏi `parse`, `parse` hỏi `read_lines`, và chỉ khi đó một dòng mới được đọc.

Chia như vậy còn có lợi khi test: `parse` nhận **bất kỳ** iterable nào, nên test chỉ cần một danh sách chuỗi.

## Dòng hỏng

Có ba cách xử lý một dòng sai dạng:

| Cách | Hậu quả |
|---|---|
| ném lỗi và dừng | một dòng hỏng trong mười triệu dòng làm mất cả báo cáo |
| bỏ qua, không nói gì | báo cáo sai mà không ai biết |
| bỏ qua **và đếm** | có báo cáo, và biết nó đáng tin tới đâu |

Ta chọn cách thứ ba.

# Ví dụ

## Ví dụ mẫu (I Do): `log_report.py`

@@code log_report.py

Lý do của từng quyết định:

- `read_lines` là generator có `with` bên trong, nên file mở trong suốt thời gian đọc và tự đóng khi đọc xong.
- `errors="replace"` thay byte không phải UTF-8 bằng ký tự `�`. Một byte lạ không đáng để dừng cả chương trình.
- `parse` trả ra `None` cho dòng hỏng, để `summarise` là nơi **duy nhất** đếm.
- `Counter` chỉ lớn theo số giờ, không theo số dòng.
- `@dataclass` tự viết `__init__` cho `Report`; bài 039 dạy kỹ. `default_factory` tạo một `Counter` mới cho mỗi báo cáo.
- `slowest` là tuple `(ms, path)`: `max` so `ms` trước.

Chạy trên 50 000 dòng sinh bởi `make_log.py`, đo bộ nhớ bằng `tracemalloc` (`demo.py`):

@@code demo.py

@@out demo.py

File hơn 2 MB nhưng đỉnh bộ nhớ chưa tới 0,5 MB. Với file 10 GB, con số này gần như không đổi.

## Cùng làm (We Do): lấy N đường dẫn được gọi nhiều nhất

Viết bước tổng hợp khác, dùng lại `parse`:

```python
def top_paths(entries, count=3):
    return Counter(____ for entry in entries if ____).____(count)
```

Gợi ý: `entries` có thể chứa `None`. Dùng ngoặc vuông hay ngoặc tròn để không tạo danh sách trung gian?

Đáp án nằm trong `you_do.py` ở phần dưới. `Counter(...)` nhận thẳng generator expression.

## Tự làm (You Do)

1. `only_errors(entries)`: một trạm **lọc**, chỉ cho qua mã từ 400 trở lên. Nó phải lười, tức là trả về generator.
2. `read_any(path)`: đọc cả file `.gz`. Các trạm sau phải dùng được mà không sửa gì.
3. Thêm lỗi theo **đường dẫn** vào `Report`. Phải sửa những hàm nào? Vì sao `parse` không nằm trong số đó?

@@code you_do.py

Test cho cả dự án (`test_log_report.py`):

@@code test_log_report.py

`test_pipeline_is_lazy` đáng chú ý: nguồn dữ liệu ném lỗi nếu bị đọc quá dòng đầu. Nếu ai đó đổi `parse` thành trả về danh sách, test này báo ngay.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **`readlines()` ở đầu dây chuyền.** Nó nạp cả file, còn tốn hơn kích thước file vì mỗi dòng là một đối tượng. Một trạm làm vậy là mất hết lợi ích của các trạm khác. `list(...)` và
   `sorted(...)` giữa dây chuyền cũng thế.
2. **Đóng file trước khi dùng generator.** Generator chưa đọc gì khi khối `with` kết thúc. Đặt `with` bên trong hàm generator, như `read_lines`.
3. **`except Exception: pass` cho dòng hỏng.** Nó nuốt cả lỗi trong code của bạn. Chỉ xử lý đúng trường hợp `match is None`, và đếm.

# Tóm tắt

- Chia thành trạm nhỏ, mỗi trạm nhận iterable và trả ra từng phần tử.
- Bộ nhớ phụ thuộc vào kết quả tổng hợp, không phụ thuộc kích thước file.
- Dòng hỏng thì bỏ qua và đếm, đừng im lặng.
- Trạm nhận iterable bất kỳ nên test không cần file.

Bài tiếp theo: `038-type-hints`, ghi rõ hàm nhận gì và trả về gì.
=====QUIZ
# Quiz: Dây chuyền generator

Trả lời mà không mở lại bài.

1. Trong dây chuyền `read → parse → summarise`, trạm nào quyết định khi nào một dòng được đọc?
2. Vì sao bộ nhớ gần như không đổi khi file lớn gấp 100 lần? Cấu trúc nào vẫn có thể lớn lên?
3. Nêu ba cách xử lý dòng hỏng và nhược điểm của từng cách.
4. Đoạn sau báo `ValueError: I/O operation on closed file`. Vì sao?

   ```python
   with open(path) as file:
       rows = (parse(line) for line in file)
   print(sum(1 for _ in rows))
   ```

5. Thêm `sorted(...)` vào giữa dây chuyền ảnh hưởng gì tới bộ nhớ?
6. Làm sao kiểm tra bằng test rằng một trạm là lười?
7. Muốn đọc thêm file nén, vì sao chỉ cần viết trạm đọc mới?
8. Báo cáo ghi "0 lỗi" cho một file mà mọi dòng đều sai dạng. Con số nào trong `Report` giúp phát hiện?

<details><summary>Đáp án gợi ý</summary>

1. Trạm cuối: nó hỏi thì các trạm trước mới chạy.
2. Mỗi lúc chỉ có một dòng trong bộ nhớ. `Counter` vẫn lớn theo số khóa khác nhau, ví dụ số đường dẫn.
3. Dừng: mất báo cáo vì một dòng. Bỏ qua im lặng: số liệu sai mà không biết. Bỏ qua và đếm: phải nhớ đọc con số đó.
4. Generator chỉ đọc khi được hỏi, lúc đó file đã đóng.
5. `sorted` phải giữ mọi phần tử, nên bộ nhớ tăng theo file.
6. Cho nguồn dữ liệu ném lỗi nếu bị đọc quá phần cần thiết, rồi chỉ lấy một phần tử.
7. Các trạm sau chỉ cần một iterable các dòng, không quan tâm dòng đến từ đâu.
8. `skipped` lớn trong khi `total` bằng 0.

</details>
