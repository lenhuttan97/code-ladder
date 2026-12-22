---
title: "Lớp và đối tượng"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/011-methods
status: verified
scene3d: null
sources:
  - https://dev.java/learn/classes-objects/creating-classes/  # khai báo lớp, trường
  - https://dev.java/learn/classes-objects/creating-objects/  # new, tham chiếu
  - https://dev.java/learn/classes-objects/more-on-classes/  # static và instance
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết một lớp có trường (dữ liệu) và phương thức (hành động).
- Tạo nhiều đối tượng bằng `new` và gọi phương thức trên từng đối tượng.
- Phân biệt phương thức `static` với phương thức của đối tượng.
- Giải thích vì sao `b = a` không tạo ra đối tượng mới, và sửa `NullPointerException`.

# Giải thích

Muốn quản lý 30 con vật nuôi, mỗi con có tên, tuổi, cân nặng, ta có thể tạo ba mảng song song. Sắp xếp
một mảng mà quên hai mảng kia là dữ liệu lẫn lộn. **Lớp** (class) cho phép tạo một kiểu mới, gói các dữ
liệu đi cùng nhau vào một chỗ.

## 1. Lớp là bản mô tả, đối tượng là thứ cụ thể

```java
class Pet {
    String name;
    int age;
}
```

`Pet` mô tả: thú cưng nào cũng có tên và tuổi. Nó chưa phải con vật nào. `new Pet()` tạo ra một **đối
tượng** (object) cụ thể, có `name` và `age` riêng. `name`, `age` gọi là **trường** (field).

Trường chưa gán có giá trị mặc định: số là `0`, `boolean` là `false`, kiểu lớp như `String` là `null`.

## 2. Phương thức của đối tượng

Phương thức không có `static` thuộc về từng đối tượng. `cat.birthday()` làm việc với `age` của `cat`,
`dog.birthday()` với `age` của `dog`. Bên trong, viết `age` là hiểu ngay trường của đối tượng đang được
gọi.

Phương thức `static` thuộc về lớp, không gắn với đối tượng nào. Vì vậy nó không đọc được `age`: tuổi của
con nào? `main` là `static` nên cũng thế.

## 3. Biến giữ tham chiếu, không giữ đối tượng

`Pet cat = new Pet();` tạo đối tượng ở một nơi trong bộ nhớ, còn `cat` giữ **tham chiếu** (reference), tức
là đường tới đối tượng đó. `Pet other = cat;` chép tham chiếu: hai biến, một con mèo. Mảng ở bài 011 cũng
vậy.

`null` nghĩa là không trỏ tới đối tượng nào. Gọi phương thức trên `null` thì chương trình dừng với
`NullPointerException`.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

Lớp mô tả, file `demo/Pet.java`:

```java
class Pet {
    String name;
    int age;
    double weight;

    void birthday() {
        age++;
    }

    boolean needsDiet(double maxWeight) {
        return weight > maxWeight;
    }

    String describe() {
        return name + ", " + age + " tuổi, " + weight + " kg";
    }
}
```

Chương trình dùng nó, file `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Pet cat = new Pet();
        cat.name = "Mun";
        cat.age = 2;
        cat.weight = 6.5;

        Pet dog = new Pet();
        dog.name = "Vàng";
        dog.age = 4;
        dog.weight = 12;

        cat.birthday();
        System.out.println(cat.describe());
        System.out.println(dog.describe());
        System.out.println("Mun cần ăn kiêng: " + cat.needsDiet(5));
    }
}
```

```text
Mun, 3 tuổi, 6.5 kg
Vàng, 4 tuổi, 12.0 kg
Mun cần ăn kiêng: true
```

Vì sao viết thế này?

- Mỗi lớp một file, tên file trùng tên lớp. Cả hai nằm cùng thư mục nên `Main` thấy được `Pet`.
- `birthday()` chỉ tăng tuổi của `cat`; `dog` vẫn 4 tuổi.
- `needsDiet` nhận ngưỡng qua tham số vì mỗi loài một khác; cân nặng thì lấy từ chính đối tượng.
- `describe()` trả về chuỗi thay vì in, để chỗ gọi in, ghi file hay so sánh đều được.

## Cùng làm (We Do)

Yêu cầu: lớp `Playlist` đếm số bài và tổng số giây. Phương thức `add(int seconds)` thêm một bài;
`minutes()` trả về số phút làm tròn xuống.

Điền các chỗ trống. Gợi ý: `count` bắt đầu bằng bao nhiêu nếu không gán gì?

```java
class Playlist {
    String name;
    int count;
    int totalSeconds;

    ____ add(int seconds) {
        ____;
        totalSeconds += seconds;
    }

    int minutes() {
        ____;
    }
}
```

Đáp án, file `weDo/Playlist.java`:

```java
class Playlist {
    String name;
    int count;
    int totalSeconds;

    void add(int seconds) {
        count++;
        totalSeconds += seconds;
    }

    int minutes() {
        return totalSeconds / 60;
    }
}
```

File `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Playlist focus = new Playlist();
        focus.name = "Tập trung";
        focus.add(200);
        focus.add(250);

        Playlist empty = new Playlist();
        System.out.println(focus.name + ": " + focus.count + " bài, " + focus.minutes() + " phút");
        System.out.println(empty.name + ": " + empty.count + " bài");
    }
}
```

```text
Tập trung: 2 bài, 7 phút
null: 0 bài
```

`empty.name` in ra `null` vì chưa ai đặt tên. Bài 013 dạy cách bắt buộc phải có tên ngay lúc tạo.

## Tự làm (You Do)

1. **`youDo1/`** — lớp `Book` có `title`, `pages` và `isLong()` (trên 300 trang). Tạo hai cuốn 120 và 450
   trang. Kết quả: `false`, `true`.
2. **`youDo2/`** — lớp `Counter` có `increase()` và `reset()`. Hai bộ đếm: bộ một tăng hai lần rồi đặt lại,
   bộ hai tăng một lần. Kết quả: `0`, `1`.
3. **`youDo3/`** — lớp `Lamp` có `boolean on`, `toggle()` đổi trạng thái, `status()` trả về `"sáng"` hoặc
   `"tắt"`. In trạng thái ban đầu, bật một lần, bật lần nữa. Kết quả: `tắt`, `sáng`, `tắt`.
4. **`youDo4/`** — tạo mảng `Pet[]` ba con, dùng vòng lặp tìm và in tên con nặng nhất. Dùng lại lớp `Pet` ở
   ví dụ mẫu. Cân nặng 6.5, 12, 3. Kết quả: `Vàng`.

# Lỗi hay gặp

## 1. Gọi phương thức trên `null`

Sai, file `brokenNull/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Student[] students = new Student[2];
        students[0].study();
    }
}

class Student {
    int hours;

    void study() {
        hours++;
    }
}
```

```text
java.lang.NullPointerException: Cannot invoke "Student.study()" because "<local1>[0]" is null
```

Vì sao: `new Student[2]` tạo mảng có hai ô, mỗi ô là `null`, chưa có học sinh nào. Thông báo nói rõ thứ gì
đang `null`. Cách sửa: `students[0] = new Student();` trước khi dùng.

## 2. Đọc trường từ phương thức `static`

Sai, file `brokenStatic/Main.java`:

```java
public class Main {
    int count = 3;

    public static void main(String[] args) {
        System.out.println(count);
    }
}
```

```text
error: non-static variable count cannot be referenced from a static context
```

Vì sao: `count` thuộc về từng đối tượng `Main`, mà `main` chạy khi chưa có đối tượng nào. Cách sửa: tạo đối
tượng rồi đọc `new Main().count`, hoặc khai báo biến ngay trong `main`. Đừng thêm `static` khắp nơi cho hết
lỗi; khi đó mọi đối tượng dùng chung một giá trị.

## 3. Tưởng gán là sao chép

Đoạn này chạy nhưng dễ gây bất ngờ, file `wrongCopy/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Point a = new Point();
        a.x = 1;
        Point b = a;
        b.x = 9;
        System.out.println(a.x);
        System.out.println(a == b);
    }
}

class Point {
    int x;
}
```

```text
9
true
```

Vì sao: `b = a` chép tham chiếu, cả hai trỏ tới một điểm. Với đối tượng, `==` hỏi "có phải cùng một đối
tượng không". Cách sửa: tạo `new Point()` rồi chép từng trường.

# Tóm tắt

- Lớp gom trường và phương thức; `new` tạo đối tượng có dữ liệu riêng.
- Phương thức không `static` làm việc với trường của đối tượng được gọi.
- Biến kiểu lớp giữ tham chiếu; gán là chép tham chiếu.
- `null` là không có đối tượng; mảng đối tượng mới tạo toàn `null`.

Bài tiếp theo: `013-constructors` — bắt buộc đủ dữ liệu ngay khi tạo đối tượng.
