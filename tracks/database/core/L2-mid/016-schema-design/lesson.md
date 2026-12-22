---
title: "Thiết kế lược đồ: từ yêu cầu đến bảng"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L1-junior/012-constraints
  - tracks/database/core/L1-junior/015-compare-engines
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/ddl.html
  - https://www.postgresql.org/docs/current/ddl-constraints.html  # primary key, foreign key, many-to-many
  - https://sqlite.org/foreignkeys.html  # foreign keys are off by default
  - https://mermaid.js.org/syntax/entityRelationshipDiagram.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tách yêu cầu bằng lời thành thực thể, thuộc tính và quan hệ.
2. Vẽ sơ đồ ER có ghi rõ quan hệ 1-n và n-n.
3. Chuyển sơ đồ ER thành lệnh `CREATE TABLE` với khóa chính và khóa ngoại đúng chỗ.
4. Giải thích vì sao quan hệ n-n cần một bảng nối.

# Giải thích

Bài 012 đã dạy từng ràng buộc: `PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `NOT NULL`.
Bài này trả lời câu hỏi đứng trước đó: cần những bảng nào, và khóa ngoại đặt ở bảng
nào? Đổi cấu trúc bảng khi đã có dữ liệu thật tốn công hơn nhiều so với sửa một hình vẽ.

Ta dùng một yêu cầu xuyên suốt:

> Trung tâm có nhiều khóa học. Mỗi khóa do một giáo viên dạy. Một học viên học được
> nhiều khóa, và một khóa có nhiều học viên. Cần biết ngày từng học viên ghi danh.

## Bước 1: tìm thực thể và thuộc tính

**Thực thể** (entity) là thứ ta cần lưu và phân biệt từng cái: giáo viên, khóa học, học
viên. Mỗi thực thể thành một bảng. **Thuộc tính** là thông tin mô tả nó, như tên hay
email, và thành cột.

Mẹo phân biệt: nếu thứ đó có thông tin riêng cần lưu và có thể tồn tại độc lập, nó
thường là thực thể. "Email" chỉ mô tả học viên nên là thuộc tính.

## Bước 2: xác định quan hệ bằng hai câu hỏi

Với mỗi cặp thực thể, hỏi theo cả hai chiều:

| Cặp | Một A có nhiều B? | Một B có nhiều A? | Quan hệ |
|---|---|---|---|
| giáo viên – khóa học | có | không | 1-n |
| học viên – khóa học | có | có | n-n |

Hỏi một chiều là chưa đủ: nếu chỉ hỏi "một học viên học nhiều khóa?", bạn sẽ tưởng đây
là quan hệ 1-n.

**Sơ đồ ER** (entity-relationship diagram) vẽ lại kết quả. Dấu `||` là "đúng một",
dấu `o{` là "không hoặc nhiều":

```mermaid
erDiagram
    TEACHERS ||--o{ COURSES : "dạy"
    STUDENTS ||--o{ ENROLLMENTS : "ghi danh"
    COURSES ||--o{ ENROLLMENTS : "có"
```

Hình không có đường nối thẳng từ `STUDENTS` sang `COURSES`. Bước 3 giải thích lý do.

## Bước 3: đặt khóa ngoại

- **1-n: khóa ngoại nằm ở phía "nhiều".** Mỗi khóa học có đúng một giáo viên, nên một
  cột `courses.teacher_id` là đủ. Đặt ngược lại, `teachers` sẽ cần số cột không biết trước.
- **n-n: thêm một bảng nối.** Một cột chỉ chứa được một giá trị, nên không bên nào chứa
  nổi khóa ngoại. Bảng nối `enrollments` lưu mỗi cặp (học viên, khóa học) thành một hàng.
  Thông tin của chính cặp đó, như ngày ghi danh, cũng nằm ở đây.

## Bước 4: chọn khóa chính

- **Khóa thay thế** (surrogate key) là số `id` không mang ý nghĩa. **Khóa tự nhiên**
  (natural key) lấy từ dữ liệu thật, ví dụ email.
- Bảng thực thể nên dùng `id`, vì email có thể đổi, mà đổi khóa chính thì phải đổi theo
  mọi khóa ngoại trỏ tới nó. Email vẫn cần `UNIQUE` để không có hai tài khoản trùng.
- Bảng nối thường dùng **khóa chính ghép** từ hai khóa ngoại: nó chặn luôn việc ghi danh
  trùng.

# Ví dụ

## Ví dụ mẫu (I Do): trung tâm dạy học

Lược đồ nằm trong `setup.sql`:

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE teachers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    teacher_id INTEGER NOT NULL REFERENCES teachers (id)
);

CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE enrollments (
    student_id INTEGER NOT NULL REFERENCES students (id),
    course_id INTEGER NOT NULL REFERENCES courses (id),
    enrolled_on TEXT NOT NULL,
    PRIMARY KEY (student_id, course_id)
);
```

Lý do của từng quyết định:

- `courses.teacher_id` có `NOT NULL` vì yêu cầu nói mỗi khóa do một giáo viên dạy. Nếu
  cho phép khóa chưa có người dạy, bỏ `NOT NULL`.
- `students.email` là `UNIQUE` nhưng không phải khóa chính, vì học viên có thể đổi email.
- `enrolled_on` nằm ở `enrollments`: đặt ở `students` thì chỉ lưu được một ngày cho mọi
  khóa của học viên đó.
- `PRAGMA foreign_keys = ON` cần cho SQLite, vì mặc định SQLite không kiểm tra khóa ngoại.
  PostgreSQL và MySQL (InnoDB) luôn kiểm tra.

Thử lược đồ bằng dữ liệu và hai câu hỏi thật (`demo.sql`):

```sql
INSERT INTO teachers VALUES (1, 'Hạnh'), (2, 'Dũng');
INSERT INTO courses VALUES (10, 'SQL', 1), (11, 'Python', 1), (12, 'Git', 2);
INSERT INTO students VALUES (1, 'Lan', 'lan@example.com'), (2, 'Minh', 'minh@example.com');
INSERT INTO enrollments VALUES (1, 10, '2026-09-01'), (1, 12, '2026-09-03'), (2, 10, '2026-09-02');

SELECT teachers.name AS teacher, courses.title
FROM teachers
JOIN courses ON courses.teacher_id = teachers.id
ORDER BY courses.id;

SELECT students.name AS student, courses.title, enrollments.enrolled_on
FROM enrollments
JOIN students ON students.id = enrollments.student_id
JOIN courses ON courses.id = enrollments.course_id
ORDER BY students.name, courses.title;
```

Chạy `python3 run_sql.py setup.sql demo.sql`:

```
-- teacher | title
Hạnh | SQL
Hạnh | Python
Dũng | Git
-- student | title | enrolled_on
Lan | Git | 2026-09-03
Lan | SQL | 2026-09-01
Minh | SQL | 2026-09-02
```

Lược đồ trả lời được cả hai câu hỏi bằng `JOIN` bình thường. Đây là cách kiểm tra rẻ
nhất: viết truy vấn cho các màn hình chính trước khi chốt lược đồ.

## Cùng làm (We Do): bài viết và nhãn

Yêu cầu: một bài viết gắn được nhiều nhãn, một nhãn dùng cho nhiều bài. Tên nhãn không
được trùng. Hãy trả lời hai câu hỏi ở bước 2 trước, rồi điền chỗ trống:

```sql
CREATE TABLE posts (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
);
CREATE TABLE tags (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL ____
);
CREATE TABLE post_tags (
    post_id INTEGER NOT NULL REFERENCES ____,
    tag_id INTEGER NOT NULL REFERENCES ____,
    PRIMARY KEY (____)
);
```

Gợi ý: chỗ trống cuối phải khiến việc gắn cùng một nhãn hai lần vào một bài bị từ chối.

Đáp án, kèm truy vấn tìm các bài có nhãn `beginner` (`we_do.sql`):

```sql
CREATE TABLE posts (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
);
CREATE TABLE tags (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE post_tags (
    post_id INTEGER NOT NULL REFERENCES posts (id),
    tag_id INTEGER NOT NULL REFERENCES tags (id),
    PRIMARY KEY (post_id, tag_id)
);
INSERT INTO posts VALUES (1, 'Học JOIN trong 10 phút'), (2, 'Cài Git');
INSERT INTO tags VALUES (1, 'sql'), (2, 'beginner');
INSERT INTO post_tags VALUES (1, 1), (1, 2), (2, 2);

SELECT posts.title
FROM post_tags
JOIN posts ON posts.id = post_tags.post_id
JOIN tags ON tags.id = post_tags.tag_id
WHERE tags.name = 'beginner'
ORDER BY posts.id;
```

```
-- title
Học JOIN trong 10 phút
Cài Git
```

## Tự làm (You Do)

Vẽ sơ đồ ER trước, rồi viết `CREATE TABLE` và vài hàng dữ liệu. Lời giải nằm trong `code/`.

1. `you_do_1.sql`: một khách hàng có nhiều địa chỉ giao hàng, mỗi địa chỉ thuộc một
   khách. Đếm số địa chỉ của từng khách.
2. `you_do_2.sql`: phim và diễn viên. Một diễn viên có thể đóng **hai vai** trong cùng
   một phim, và cần lưu tên vai. Khóa chính của bảng nối phải gồm những cột nào?
3. `you_do_3.sql`: mỗi người dùng có **tối đa một** hồ sơ (quan hệ 1-1). Dùng khóa nào ở
   bảng hồ sơ để không thể có hồ sơ thứ hai? Liệt kê cả người chưa có hồ sơ.

Kết quả đúng của bài 2:

```
-- name | title | role_name
An | Phim A | người anh
An | Phim A | người em
Bình | Phim A | bác sĩ
Bình | Phim B | giáo viên
```

# Lỗi hay gặp

## 1. Nhét danh sách id vào một cột

`misconception_id_list.sql` tìm học viên của khóa 10:

```sql
CREATE TABLE students_bad (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    course_ids TEXT NOT NULL
);
INSERT INTO students_bad VALUES (1, 'Lan', '10,12'), (2, 'Minh', '110');

SELECT name FROM students_bad WHERE course_ids LIKE '%10%';
```

```
-- name
Lan
Minh
```

Minh học khóa `110`, không học khóa `10`, nhưng vẫn lọt vào kết quả.

Vì sao: với cơ sở dữ liệu, `'10,12'` chỉ là một chuỗi. Nó không kiểm tra được khóa ngoại
và chỉ có thể so khớp ký tự.

Sửa: dùng bảng nối, mỗi cặp một hàng.

## 2. Quên bật khóa ngoại trong SQLite

`misconception_fk_off.sql` thêm một khóa học của giáo viên 99, người không tồn tại:

```sql
PRAGMA foreign_keys = OFF;
INSERT INTO courses VALUES (10, 'SQL', 99);
SELECT id, title, teacher_id FROM courses;
```

```
-- id | title | teacher_id
10 | SQL | 99
```

Hàng sai vẫn được lưu, không có lỗi nào. Khi bật kiểm tra (`broken_fk_on.sql`), cùng lệnh
`INSERT` đó bị chặn:

```
ERROR: FOREIGN KEY constraint failed
```

Vì sao: SQLite mặc định tắt kiểm tra khóa ngoại và phải bật lại **cho từng kết nối**.

Sửa: chạy `PRAGMA foreign_keys = ON` ngay sau khi mở kết nối.

## 3. Bảng nối thiếu khóa chính ghép

Nếu `enrollments` chỉ có hai cột khóa ngoại mà không có khóa chính ghép, Lan có thể ghi
danh khóa SQL hai lần và mọi phép đếm đều sai. Với lược đồ của bài này
(`broken_duplicate_enrollment.sql`), lần ghi danh thứ hai bị từ chối:

```
ERROR: UNIQUE constraint failed: enrollments.student_id, enrollments.course_id
```

Lỗi này là điều ta muốn thấy: dữ liệu sai bị chặn ngay khi ghi.

# Tóm tắt

- Thực thể thành bảng, thuộc tính thành cột.
- Xác định quan hệ bằng câu hỏi "một A có nhiều B?" theo cả hai chiều.
- 1-n: khóa ngoại ở phía "nhiều". n-n: thêm bảng nối.
- Thông tin của một cặp, như ngày ghi danh, thuộc về bảng nối.
- Bảng thực thể dùng `id` làm khóa chính, còn khóa tự nhiên đặt `UNIQUE`.

Bài tiếp theo: `017-normalization`, cách phát hiện một bảng đang lưu cùng một thông tin ở
nhiều chỗ.
