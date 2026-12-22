---
title: "Constructor: tạo đối tượng đủ dữ liệu"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/012-classes-and-objects
status: verified
scene3d: null
sources:
  - https://dev.java/learn/classes-objects/creating-classes/  # constructor
  - https://dev.java/learn/classes-objects/more-on-classes/  # this, this(...)
  - https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.8.9  # constructor mặc định
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết constructor nhận dữ liệu và gán vào trường bằng `this`.
- Nạp chồng constructor và cho chúng gọi nhau bằng `this(...)`.
- Giải thích khi nào Java tự tạo constructor rỗng và khi nào không.
- Từ chối dữ liệu sai ngay lúc tạo đối tượng.

# Giải thích

Ở bài 012, `new Playlist()` tạo ra một playlist tên `null` rồi mới gán từng trường. Quên một dòng gán là có
đối tượng thiếu dữ liệu, và lỗi hiện ra ở chỗ rất xa. **Constructor** (hàm khởi tạo) là đoạn code chạy ngay
khi `new`, buộc người tạo đưa đủ dữ liệu.

## 1. Cú pháp

```java
class Pet {
    String name;

    Pet(String name) {
        this.name = name;
    }
}
```

Constructor có tên **trùng tên lớp** và **không có kiểu trả về**, kể cả `void`. `new Pet("Mun")` tạo đối
tượng rồi chạy constructor với `"Mun"`.

## 2. `this`

Trong constructor trên có hai thứ tên `name`: tham số và trường. Tên gần nhất thắng, nên `name` là tham số,
còn `this.name` là trường của đối tượng đang được tạo. Đặt tham số trùng tên trường là thói quen phổ biến, và
`this` là bắt buộc khi đó.

## 3. Constructor mặc định

Lớp không viết constructor nào thì Java tự thêm một cái rỗng, nhờ vậy `new Pet()` ở bài 012 chạy được. Viết
**bất kỳ** constructor nào thì cái rỗng đó không còn nữa. Đây là điều ta muốn: hết đường tạo thú cưng không
tên.

## 4. Nhiều constructor

Constructor cũng nạp chồng được. Để không lặp code, cái ít tham số gọi cái đủ tham số bằng `this(...)`. Trên
Java 21, `this(...)` phải là dòng đầu tiên.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/Course.java`:

```java
class Course {
    String title;
    int maxStudents;
    int enrolled;

    Course(String title, int maxStudents) {
        if (maxStudents <= 0) {
            throw new IllegalArgumentException("Số chỗ phải lớn hơn 0: " + maxStudents);
        }
        this.title = title;
        this.maxStudents = maxStudents;
    }

    Course(String title) {
        this(title, 30);
    }

    int seatsLeft() {
        return maxStudents - enrolled;
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Course java = new Course("Java", 12);
        Course git = new Course("Git");
        java.enrolled = 5;
        System.out.println(java.title + ": còn " + java.seatsLeft() + " chỗ");
        System.out.println(git.title + ": còn " + git.seatsLeft() + " chỗ");
    }
}
```

```text
Java: còn 7 chỗ
Git: còn 30 chỗ
```

Vì sao viết thế này?

- Không có `enrolled` trong tham số: khóa mới tạo luôn có 0 học viên, giá trị mặc định đã đúng.
- `throw new IllegalArgumentException(...)` dừng việc tạo và báo lý do. Khóa học âm chỗ không bao giờ tồn tại
  được. Bài 023 dạy kỹ về ngoại lệ; giờ chỉ cần nhớ mẫu này.
- Kiểm tra nằm trong constructor đủ tham số; `Course(String)` gọi lại nó nên cũng được kiểm tra.
- Số 30 chỉ xuất hiện một chỗ.

## Cùng làm (We Do)

Yêu cầu: lớp `Rectangle` tạo được theo hai cách: `new Rectangle(4, 3)` và hình vuông `new Rectangle(5)`.

Điền các chỗ trống. Gợi ý: hình vuông là hình chữ nhật có hai cạnh thế nào?

```java
class Rectangle {
    int width;
    int height;

    Rectangle(int width, int height) {
        ____ = width;
        ____ = height;
    }

    ____(int side) {
        ____;
    }

    int area() {
        return width * height;
    }
}
```

Đáp án, file `weDo/Rectangle.java`:

```java
class Rectangle {
    int width;
    int height;

    Rectangle(int width, int height) {
        this.width = width;
        this.height = height;
    }

    Rectangle(int side) {
        this(side, side);
    }

    int area() {
        return width * height;
    }
}
```

File `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(new Rectangle(4, 3).area());
        System.out.println(new Rectangle(5).area());
    }
}
```

```text
12
25
```

## Tự làm (You Do)

1. **`youDo1/`** — lớp `Student(String name, int age)` có `introduce()` trả về `Lan, 20 tuổi`.
2. **`youDo2/`** — lớp `Timer` có constructor `(int minutes, int seconds)` lưu **tổng số giây** vào một trường,
   và constructor `(int minutes)`. In tổng giây của `new Timer(1, 30)` và `new Timer(2)`. Kết quả: `90`,
   `120`.
3. **`brokenYouDo3/`** — lớp `Email` có constructor từ chối chuỗi không chứa `@` bằng
   `IllegalArgumentException`. Tạo `new Email("lan.example.com")`. Chương trình phải dừng với thông báo
   `Email không hợp lệ: lan.example.com`.

# Lỗi hay gặp

## 1. Thêm constructor rồi `new` không tham số

Sai, file `brokenNoDefault/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Pet cat = new Pet();
        System.out.println(cat.name);
    }
}

class Pet {
    String name;

    Pet(String name) {
        this.name = name;
    }
}
```

```text
error: constructor Pet in class Pet cannot be applied to given types;
```

Vì sao: đã viết một constructor nên Java không tự thêm cái rỗng. Cách sửa: `new Pet("Mun")`. Chỉ thêm
constructor rỗng khi đối tượng thật sự có nghĩa mà không cần dữ liệu.

## 2. Quên `this`

Đoạn này biên dịch được nhưng mất dữ liệu, file `wrongNoThis/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(new Pet("Mun").name);
    }
}

class Pet {
    String name;

    Pet(String name) {
        name = name;
    }
}
```

```text
null
```

Vì sao: cả hai chữ `name` đều là tham số, nó được gán cho chính nó. Trường vẫn `null`. Cách sửa:
`this.name = name;`.

## 3. Viết `void` trước constructor

Đoạn này biên dịch được nhưng constructor không chạy, file `wrongVoid/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(new Counter().value);
    }
}

class Counter {
    int value;

    void Counter() {
        value = 10;
    }
}
```

```text
0
```

Vì sao: có `void` thì đó là một phương thức thường, tình cờ trùng tên lớp. `new Counter()` dùng constructor
rỗng do Java thêm. Cách sửa: bỏ `void`.

# Tóm tắt

- Constructor trùng tên lớp, không có kiểu trả về, chạy khi `new`.
- `this.x` là trường, `x` là tham số khi trùng tên.
- Viết constructor nào rồi thì constructor rỗng không tự có nữa.
- `this(...)` gọi constructor khác; đặt kiểm tra ở cái đủ tham số.

Bài tiếp theo: `014-encapsulation` — không cho bên ngoài sửa bừa trường của đối tượng.
