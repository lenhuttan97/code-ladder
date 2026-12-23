title: Ruff: kiểm tra và định dạng code tự động
+ https://docs.astral.sh/ruff/rules/
+ https://docs.astral.sh/ruff/configuration/

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt *lint* (tìm lỗi) với *format* (sắp lại hình thức).
2. Chạy `ruff check`, `ruff check --fix` và `ruff format`, và biết lệnh nào sửa file.
3. Chọn nhóm quy tắc trong `pyproject.toml` cho dự án.
4. Đọc mã lỗi, tra lý do, và bỏ qua một dòng khi có lý do chính đáng.

# Giải thích

Khi review, người ta hay tốn thời gian cho những việc máy làm được: thiếu dòng trống, import thừa, nháy đơn hay nháy kép. Tệ hơn, trong lúc mải nhìn những thứ đó, lỗi thật lọt qua.

- **Formatter** sắp lại hình thức: khoảng trắng, xuống dòng, dấu nháy. Ý nghĩa của code không đổi, và cả nhóm khỏi tranh luận.
- **Linter** đọc code tìm chỗ **đáng ngờ**: biến không dùng, `except:` trống, danh sách làm giá trị mặc định.

**Ruff** làm cả hai trong một công cụ rất nhanh. Nó đọc cấu hình từ `pyproject.toml` (bài 045).

| Lệnh | Sửa file? |
|---|---|
| `ruff check` | không, chỉ báo |
| `ruff check --fix` | có, những lỗi sửa được an toàn |
| `ruff format` | có |
| `ruff format --check` | không; dùng trong CI |

## Mã quy tắc

Mỗi quy tắc có mã: chữ cái chỉ nhóm, số chỉ quy tắc.

| Nhóm | Bắt được |
|---|---|
| `F` | import thừa, biến không dùng, tên không tồn tại |
| `E` | lỗi về phong cách theo PEP 8 |
| `I` | thứ tự `import` |
| `UP` | cú pháp cũ có cách viết mới hơn |
| `B` | những cái bẫy hay gây bug |
| `SIM` | đoạn viết được gọn hơn |

# Ví dụ

## Ví dụ mẫu (I Do): dọn một file lộn xộn

`messy.py`:

@@code messy.py

Cấu hình trong `pyproject.toml`:

@@code pyproject.toml

Chạy lần lượt ba lệnh (`demo.sh`):

@@out demo.sh

Đọc kết quả:

- Lần đầu báo tất cả, chưa sửa gì. Dấu `[*]` là lỗi Ruff tự sửa được.
- `--fix` xử lý những lỗi an toàn: xóa import thừa, sắp thứ tự, đổi `List[str]` thành `list[str]`.
- Phần còn lại cần **bạn** quyết định. Ruff không biết `except:` nên bắt lỗi nào.
- `ruff format` lo dấu nháy và khoảng trắng.

### Sửa phần còn lại

Mỗi mã đều tra được lý do ngay trong terminal. `ruff rule B006` bắt đầu như sau (`explain.sh`):

@@out explain.sh

`clean.py` là bản sau khi sửa tay:

@@code clean.py

@@out verify.sh

Hai lỗi trong số đó là bug thật: danh sách `seen=[]` được dùng chung cho mọi lần gọi, và `except:` nuốt cả `Ctrl+C`.

## Cùng làm (We Do): thêm vào một dự án cũ

Dự án có 400 file chưa từng dùng linter. Bật hết quy tắc thì ra 5000 lỗi. Xếp các bước sau theo thứ tự hợp lý:

- a. bật thêm nhóm `B`, sửa, rồi tới nhóm khác
- b. `ruff format` trong **một** commit riêng
- c. chỉ bật nhóm `F`, sửa hết
- d. thêm `ruff check` và `ruff format --check` vào CI

Gợi ý: nhóm nào bắt lỗi thật nhiều nhất với ít tranh cãi nhất? Vì sao định dạng nên nằm riêng một commit?

Đáp án: b, c, d, a. Commit chỉ có định dạng thì người review bỏ qua được, và `git blame -w` hoặc `.git-blame-ignore-revs` bỏ qua được nó.

## Tự làm (You Do)

1. Chép `messy.py` ra ngoài và tự sửa tới khi `ruff check` báo `All checks passed!`, không nhìn `clean.py`.
2. Thêm nhóm `S` (bảo mật) vào `select` rồi chạy trên một dự án của bạn. Nó tìm ra gì?
3. Cài tiện ích Ruff cho VS Code và bật định dạng khi lưu.
4. Viết hai bước cho GitHub Actions (`git/core#022`) để chặn code chưa định dạng.

Bài 4: `ruff check .` và `ruff format --check .`; cả hai trả về mã khác 0 khi có vấn đề.

# Lỗi hay gặp

1. **`# noqa` không ghi mã.** Nó tắt **mọi** quy tắc trên dòng đó, gồm cả lỗi mới sau này. Viết `# noqa: F401`, kèm lý do. Quy tắc `RUF100` tìm những `noqa` đã thừa (`noqa.sh`):

@@out noqa.sh

2. **Chạy `--unsafe-fixes` cho nhanh.** Những sửa đổi đó có thể làm đổi hành vi. Chỉ dùng khi đọc lại từng chỗ.
3. **Mỗi người một phiên bản Ruff.** Quy tắc thay đổi theo phiên bản, nên máy bạn xanh mà CI đỏ. Đặt nó vào nhóm `dev` và để file khóa giữ phiên bản.
4. **Tin rằng sạch lỗi lint là code đúng.** Linter không biết yêu cầu của bạn. Vẫn cần test và type hint.
5. **Dùng thêm Black, isort, Flake8 song song.** Chúng làm cùng việc và có thể sửa qua sửa lại lẫn nhau.

# Tóm tắt

- `ruff check` tìm lỗi, `ruff format` sắp hình thức.
- `--fix` chỉ sửa chỗ an toàn; phần còn lại cần suy nghĩ.
- Chọn nhóm quy tắc trong `pyproject.toml`, bật dần.
- `noqa` luôn kèm mã.
- Chạy cả hai lệnh trong CI.

Bài tiếp theo: `047-build-and-publish`, đóng gói để người khác cài bằng `pip`.
=====QUIZ
# Quiz: Ruff

Trả lời mà không mở lại bài.

1. Linter và formatter khác nhau thế nào? Cái nào có thể tìm ra bug?
2. Lệnh nào dùng trong CI để kiểm tra định dạng mà không sửa file?
3. `F401 [*]` ở cuối dòng báo lỗi có ý nghĩa gì?
4. Vì sao Ruff không tự sửa `except:` trống?
5. `def add(item, items=[])` bị báo `B006`. Bug là gì? Viết lại.
6. Đồng nghiệp viết `# noqa` ở 30 dòng. Nêu vấn đề và cách viết đúng.
7. Viết cấu hình bật nhóm `F`, `I`, `B` và dòng dài tối đa 100.
8. Vì sao nên để việc định dạng cả dự án trong một commit riêng?

<details><summary>Đáp án gợi ý</summary>

1. Formatter chỉ đổi hình thức; linter tìm chỗ đáng ngờ và có thể tìm ra bug.
2. `ruff format --check`.
3. Import không dùng; Ruff tự sửa được bằng `--fix`.
4. Nó không biết bạn định bắt loại lỗi nào.
5. Danh sách mặc định được dùng chung cho mọi lần gọi. `items=None`, rồi tạo mới bên trong.
6. Mọi lỗi trên các dòng đó đều bị che. `# noqa: <mã>` kèm lý do.
7. `[tool.ruff]` `line-length = 100`; `[tool.ruff.lint]` `select = ["F", "I", "B"]`.
8. Người review không phải tìm thay đổi thật giữa hàng nghìn dòng định dạng.

</details>
