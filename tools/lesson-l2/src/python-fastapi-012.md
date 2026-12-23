title: Migration với Alembic: đổi bảng mà không mất dữ liệu
+ https://alembic.sqlalchemy.org/en/latest/autogenerate.html
+ https://alembic.sqlalchemy.org/en/latest/batch.html

# Mục tiêu

Sau bài này, người học làm được:

1. Chạy migration tiến, lùi, và xem cơ sở dữ liệu đang ở bản nào.
2. Để Alembic sinh migration từ thay đổi của model, rồi **đọc lại** trước khi chạy.
3. Viết migration thêm cột bắt buộc vào bảng đã có dữ liệu.
4. Viết test bảo đảm migration và model không lệch nhau.

# Giải thích

`database/core#020` tự viết một công cụ migration nhỏ. **Alembic** là công cụ đó cho SQLAlchemy, với thêm một khả năng: nó so **model** của bạn với **bảng thật** rồi viết nháp phần khác biệt.

- Mỗi migration là một file Python có `revision` (mã của nó) và `down_revision` (mã của cái đứng trước). Chúng nối thành một chuỗi.
- Bảng `alembic_version` trong cơ sở dữ liệu ghi mã hiện tại.
- `head` là đầu chuỗi, tức bản mới nhất; `base` là lúc chưa có gì.

| Lệnh | Việc |
|---|---|
| `alembic init migrations` | tạo khung, làm một lần |
| `alembic revision --autogenerate -m "..."` | viết nháp từ khác biệt giữa model và bảng |
| `alembic upgrade head` | chạy mọi migration còn thiếu |
| `alembic downgrade -1` | lùi một bước |
| `alembic check` | báo lỗi nếu model đã đổi mà chưa có migration |

# Ví dụ

## Ví dụ mẫu (I Do)

Dự án nằm trong `code/project/`. `migrations/env.py` nối Alembic với model và cơ sở dữ liệu:

@@code project/migrations/env.py

`target_metadata` là danh sách bảng mà model khai báo. `render_as_batch=True` cần cho SQLite, vì nó không sửa trực tiếp được nhiều loại ràng buộc: Alembic tạo bảng mới, chép dữ liệu sang, rồi đổi tên.

### Thêm cột bắt buộc

Bảng `customers` đã có khách. `email` phải có giá trị và không trùng. `0002_add_email.py`:

@@code project/migrations/versions/0002_add_email.py

Ba bước: thêm cột cho phép trống, điền dữ liệu cho hàng cũ, rồi mới siết ràng buộc. Làm một bước thì hàng cũ vi phạm ngay.

Chạy từ đầu (`demo.sh`):

@@out demo.sh

`downgrade` bỏ cột `email`; dữ liệu trong đó mất hẳn, đúng như bài `database/core#020` đã cảnh báo.

### Sinh tự động

Thêm `phone` vào model rồi để Alembic viết (`autogenerate.sh`):

@@out autogenerate.sh

## Cùng làm (We Do): đọc lại bản nháp

Bạn đổi tên thuộc tính `name` thành `full_name` trong model. Alembic sinh ra (`rename_trap.sh`):

@@out rename_trap.sh

1. Chạy migration này thì tên của mọi khách hàng ra sao? ____
2. Thay hai dòng đó bằng: `batch.____("name", new_column_name=____)`

Gợi ý: Alembic chỉ thấy "thiếu cột này, thừa cột kia". Nó có biết ý định của bạn không?

Đáp án: mất hết, vì cột cũ bị xóa còn cột mới trống. Dùng `alter_column` và `"full_name"`.

## Tự làm (You Do)

1. Thêm bảng `orders` có khóa ngoại tới `customers`. Sinh tự động, đọc lại, rồi chạy tiến và lùi.
2. Viết test: sau `upgrade head`, bảng thật khớp với model.
3. Viết test: mọi bước đều lùi được rồi tiến lại được.
4. Hai người cùng tạo migration từ `0002`. `alembic heads` cho gì? Lệnh `alembic merge` làm gì?

Lời giải bài 2 và 3 (`test_migrations.py`):

@@code test_migrations.py

Bài 4: hai đầu chuỗi, và `upgrade head` từ chối chạy. `merge` tạo một migration rỗng nối hai đầu. `test_only_one_head` phát hiện việc này ngay trên pull request.

# Lỗi hay gặp

1. **Chạy bản sinh tự động mà không đọc.** Đổi tên cột thành xóa rồi thêm, như trên.
2. **Sửa migration đã chạy ở nơi khác.** Máy đó không chạy lại nó. Viết cái mới.
3. **`Target database is not up to date` khi sinh migration.** Cơ sở dữ liệu của bạn đang ở bản cũ. Chạy `upgrade head` trước.
4. **Model không được nhập trong `env.py`.** `Base.metadata` trống, nên Alembic tưởng mọi bảng cần bị **xóa**. Nhập mọi module có model.
5. **Dùng cả `create_all` lẫn Alembic.** Bảng do `create_all` tạo ra không có trong `alembic_version`, rồi migration báo `table already exists`.
6. **Dùng model hiện tại bên trong migration để sửa dữ liệu.** Năm sau model đã khác, và migration cũ hỏng. Viết bằng `op.execute` hoặc khai báo bảng tạm ngay trong file.

# Tóm tắt

- Mỗi migration trỏ về cái trước nó; bảng `alembic_version` nhớ vị trí hiện tại.
- `--autogenerate` cho bản nháp; người đọc lại là bạn.
- Cột bắt buộc: thêm, điền, siết.
- Test khớp model, test lùi được, test một đầu duy nhất.

Bài tiếp theo: `013-project-notes-api`, API ghi chú có cơ sở dữ liệu, migration và phân trang.
=====QUIZ
# Quiz: Alembic

Trả lời mà không mở lại bài.

1. `revision` và `down_revision` để làm gì?
2. Alembic biết cơ sở dữ liệu đang ở bản nào bằng cách nào?
3. Viết ba bước thêm cột `country` bắt buộc vào bảng đã có 10 000 hàng.
4. Bản sinh tự động có `drop_column("price")` và `add_column("unit_price")`. Bạn làm gì?
5. Bản sinh tự động muốn xóa mọi bảng. Nguyên nhân?
6. `alembic check` trong CI phát hiện được lỗi gì?
7. Vì sao không `import` model của ứng dụng trong một migration sửa dữ liệu?
8. `Multiple head revisions are present`. Chuyện gì đã xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. Mã của migration và mã của cái đứng trước, để xếp thành chuỗi.
2. Bảng `alembic_version`.
3. Thêm cột cho phép `NULL`; `UPDATE` điền giá trị; đặt `NOT NULL`.
4. Thay bằng lệnh đổi tên cột, nếu không sẽ mất dữ liệu.
5. `env.py` chưa nhập module chứa model, nên metadata trống.
6. Model đã đổi mà quên tạo migration.
7. Model sẽ thay đổi, còn migration phải chạy được mãi.
8. Hai migration cùng nối vào một cái trước. Dùng `alembic merge heads`.

</details>
