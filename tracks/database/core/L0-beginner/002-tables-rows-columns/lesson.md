---
title: "Bảng, hàng, cột"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/001-what-is-database
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_createtable.html  # CREATE TABLE, PRIMARY KEY, NOT NULL
  - https://sqlite.org/datatype3.html  # kiểu dữ liệu và cách SQLite chuyển kiểu
  - https://sqlite.org/stricttables.html  # bảng STRICT, từ SQLite 3.37.0
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn kiểu `INTEGER`, `TEXT` hoặc `REAL` cho một cột và nêu lý do.
2. Viết `CREATE TABLE` có khóa chính (`PRIMARY KEY`) và cột bắt buộc (`NOT NULL`).
3. Phân biệt `NULL` với số `0` và chuỗi rỗng.
4. Đọc ba lỗi ràng buộc thường gặp và sửa.

# Giải thích

Bài 001 đã tạo bảng và thêm hàng, nhưng bảng đó nhận mọi thứ: hai cuốn sách trùng
`id`, một cuốn không có tên. Bài này thiết kế bảng cẩn thận hơn để dữ liệu sai bị
chặn ngay lúc thêm vào.

## 1. Kiểu dữ liệu

Mỗi cột có một tên và một kiểu. Ở bậc L0 ta dùng ba kiểu:

| Kiểu | Chứa gì | Ví dụ cột |
|---|---|---|
| `INTEGER` | số nguyên | `age`, `credits`, giá tiền tính bằng đồng |
| `REAL` | số thập phân | `grade`, `weight_kg` |
| `TEXT` | chữ | `name`, `phone` |

Tiền nên dùng `INTEGER`. `REAL` chỉ lưu gần đúng nên cộng nhiều lần có thể bị lệch.

## 2. `NULL`: chưa có giá trị

`NULL` nghĩa là "chưa biết" hoặc "chưa có". Nó không phải kiểu dữ liệu và có thể nằm
ở cột thuộc bất kỳ kiểu nào. Đừng nhầm với `0`: điểm `0` là đã thi và được không
điểm, điểm `NULL` là chưa có điểm.

## 3. `NOT NULL`: bắt buộc phải có

Viết `NOT NULL` sau kiểu thì cột đó không nhận `NULL`. Dùng cho những thứ mà thiếu
nó thì hàng vô nghĩa, ví dụ tên sinh viên.

## 4. `PRIMARY KEY`: khóa chính

**Khóa chính** là cột dùng để chỉ đúng một hàng. Hai người có thể trùng tên, nhưng
không được trùng mã. SQLite sẽ từ chối giá trị khóa chính đã có.

Riêng với `INTEGER PRIMARY KEY`, nếu bạn đưa `NULL` vào, SQLite tự đánh số tiếp
theo: 1, 2, 3... PostgreSQL và MySQL cũng tự đánh số được nhưng phải khai báo thêm
từ khóa khác.

# Ví dụ

Các file dưới đây nằm trong `code/`; chạy từng file bằng
`python3 run_sql.py <tên file>`.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    grade REAL
);
INSERT INTO students VALUES (1, 'Nguyễn Văn A', 8.5);
INSERT INTO students VALUES (2, 'Trần Thị B', NULL);
SELECT * FROM students;
```

Kết quả:

```text
-- SELECT * FROM students
1 | Nguyễn Văn A | 8.5
2 | Trần Thị B | NULL
```

Vì sao viết thế này?

- `id` là khóa chính vì hai sinh viên có thể trùng họ tên.
- `name` có `NOT NULL`: một sinh viên không tên thì không dùng được.
- `grade` là `REAL` vì có điểm lẻ như 8.5. Cột này không có `NOT NULL`, vì sinh viên
  mới nhập học chưa có điểm. Trần Thị B đang ở trường hợp đó.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: bảng `dishes` của một quán ăn. Món nào cũng phải có tên và giá; số sao
trung bình thì món mới chưa có. Kết quả cần đạt:

```text
-- SELECT * FROM dishes
1 | Phở bò | 45000 | 4.5
2 | Bún chả | 40000 | NULL
```

Chép khung dưới đây, điền các chỗ `____`, rồi chạy. Gợi ý: với mỗi cột, hỏi hai câu.
Giá trị trông như thế nào? Thiếu nó thì hàng còn dùng được không?

```sql
CREATE TABLE dishes (
    id INTEGER ____,
    name TEXT ____,
    price ____ ____,
    rating ____
);
INSERT INTO dishes VALUES (1, 'Phở bò', 45000, 4.5);
INSERT INTO dishes VALUES (2, 'Bún chả', 40000, ____);
SELECT * FROM dishes;
```

Đáp án (`we_do.sql`):

```sql
CREATE TABLE dishes (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    rating REAL
);
INSERT INTO dishes VALUES (1, 'Phở bò', 45000, 4.5);
INSERT INTO dishes VALUES (2, 'Bún chả', 40000, NULL);
SELECT * FROM dishes;
```

Nếu bạn điền `0` cho số sao của bún chả, khách sẽ tưởng món này bị chê thậm tệ.
`NULL` nói đúng hơn: chưa ai chấm.

## Tự làm (You Do)

Đáp án nằm trong `code/` và được `run.sh` kiểm tra.

1. `you_do_1.sql`: bảng `courses` (`id`, `name`, `credits`), môn nào cũng phải có
   tên. Thêm 2 môn, đọc toàn bộ.
2. `you_do_2.sql`: bảng `products` (`id`, `name`, `price`, `weight_kg`), tên và giá
   là bắt buộc. Thêm 2 sản phẩm, đọc toàn bộ.
3. `you_do_3.sql`: bảng `notes` (`id`, `content`). Thêm 2 ghi chú mà không tự
   đánh số `id`, đọc lại xem `id` là bao nhiêu.

# Lỗi hay gặp

## 1. Bỏ trống cột bắt buộc

Sai (`broken_notnull.sql`):

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    grade REAL
);
INSERT INTO students VALUES (1, NULL, 8.5);
```

Lỗi thật:

```text
-- ERROR: NOT NULL constraint failed: students.name
```

Vì sao: `name` có `NOT NULL`. Phần sau dấu hai chấm cho biết bảng và cột bị lỗi. Cách
sửa: đưa tên vào, ví dụ `'Nguyễn Văn A'`.

## 2. Trùng khóa chính

Sai (`broken_dup_pk.sql`):

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
INSERT INTO students VALUES (1, 'Nguyễn Văn A');
INSERT INTO students VALUES (1, 'Trần Thị B');
```

Lỗi thật:

```text
-- ERROR: UNIQUE constraint failed: students.id
```

Vì sao: mã `1` đã có. Thông báo ghi `UNIQUE` (không trùng) vì khóa chính luôn phải
không trùng. Cách sửa: dùng mã khác, hoặc đưa `NULL` để SQLite tự đánh số.

## 3. Hai cột cùng tên

Sai (`broken_duplicate_col.sql`):

```sql
CREATE TABLE students (
    id INTEGER,
    name TEXT,
    id INTEGER
);
```

Lỗi thật:

```text
-- ERROR: duplicate column name: id
```

Vì sao: gọi `id` thì không biết là cột nào. Cách sửa: xóa cột thừa hoặc đổi tên.

## 4. Tin rằng SQLite chặn giá trị sai kiểu

Đoán sai (`misconception_typing.sql`): cột `INTEGER` thì không cất được chữ.

```sql
CREATE TABLE exam_scores (score INTEGER);
INSERT INTO exam_scores VALUES ('9');
INSERT INTO exam_scores VALUES ('chín');
SELECT score, typeof(score) FROM exam_scores;
```

Kết quả thật, `typeof` cho biết kiểu của từng giá trị:

```text
-- SELECT score, typeof(score) FROM exam_scores
9 | integer
chín | text
```

Vì sao: SQLite cố chuyển sang số. Chuyển được thì lưu số (`'9'` thành `9`), không
được thì lưu nguyên chữ và không báo lỗi. PostgreSQL báo lỗi trong trường hợp này,
MySQL ở chế độ mặc định cũng vậy. Cách sửa: tự giữ đúng kiểu khi thêm dữ liệu. Từ
bản 3.37.0, SQLite có thêm từ khóa `STRICT` đặt sau dấu `)` của `CREATE TABLE` để bật
kiểm tra kiểu.

# Tóm tắt

- `INTEGER` cho số nguyên và tiền, `REAL` cho số thập phân, `TEXT` cho chữ.
- `NULL` là chưa có giá trị, khác `0` và khác chuỗi rỗng.
- `NOT NULL` buộc cột phải có giá trị.
- `PRIMARY KEY` chỉ đúng một hàng và không được trùng.
- SQLite mặc định không chặn giá trị sai kiểu.

Bài tiếp theo: `003-select-basics` — chọn đúng dữ liệu cần đọc từ một bảng.
