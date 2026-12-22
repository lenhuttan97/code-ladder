---
title: "Đóng gói: giữ đối tượng luôn hợp lệ"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/013-constructors
status: verified
scene3d: null
sources:
  - https://dev.java/learn/classes-objects/creating-classes/  # private, public, getter và setter
  - https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html  # bảng mức truy cập
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng `private` và `public` để chọn bên ngoài thấy được gì.
- Viết getter, và chỉ viết setter khi thật sự cần đổi.
- Nêu một bất biến của lớp và chỉ ra những chỗ giữ nó đúng.
- Dùng `final` cho trường không đổi sau khi tạo.

# Giải thích

Constructor ở bài 013 chặn được dữ liệu sai lúc tạo. Nhưng tạo xong, ai cũng viết được
`course.enrolled = -5`. **Đóng gói** (encapsulation) là giấu dữ liệu bên trong và chỉ cho thay đổi qua những
phương thức có kiểm tra.

## 1. Ai được truy cập

| Từ khóa | Trong lớp | Cùng package | Mọi nơi |
|---|---|---|---|
| `private` | có | không | không |
| (không ghi) | có | có | không |
| `public` | có | có | có |

**Package** là nhóm lớp, thường ứng với một thư mục. Còn mức `protected` gặp khi học kế thừa (bài 016). Quy tắc
đơn giản để bắt đầu: **trường luôn `private`**, phương thức cho bên ngoài dùng thì `public`, phương thức phụ
trợ thì `private`.

## 2. Bất biến

**Bất biến** (invariant) là điều luôn đúng về đối tượng, ví dụ "số học viên từ 0 tới số chỗ". Trường `private`
thì chỉ code trong lớp sửa được, nên muốn chắc bất biến đúng, bạn chỉ cần đọc một file.

## 3. Getter, và khi nào mới cần setter

**Getter** là phương thức trả về giá trị: `getTitle()`. Với `boolean` hay đặt `isFull()`.

**Setter** gán thẳng giá trị mới: `setTitle(...)`. Đừng tạo setter cho mọi trường theo thói quen; như vậy trường
`private` mà ai cũng sửa được thì chẳng khác gì `public`. Thay `setEnrolled(6)` bằng một hành động có nghĩa:
`enroll()`.

## 4. `final`

Trường `final` gán đúng một lần, trong constructor. Tên khóa học không đổi thì khai báo
`private final String title;`, trình biên dịch sẽ canh giúp. Lưu ý `final` khóa **biến**, không khóa nội dung:
mảng `final` vẫn sửa được phần tử.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/Course.java`:

```java
public class Course {
    private final String title;
    private final int maxStudents;
    private int enrolled;

    public Course(String title, int maxStudents) {
        if (maxStudents <= 0) {
            throw new IllegalArgumentException("Số chỗ phải lớn hơn 0");
        }
        this.title = title;
        this.maxStudents = maxStudents;
    }

    public boolean enroll() {
        if (isFull()) {
            return false;
        }
        enrolled++;
        return true;
    }

    public boolean isFull() {
        return enrolled == maxStudents;
    }

    public String getTitle() {
        return title;
    }

    public int getEnrolled() {
        return enrolled;
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Course git = new Course("Git", 2);
        for (int i = 1; i <= 3; i++) {
            System.out.println("Người " + i + ": " + (git.enroll() ? "vào lớp" : "hết chỗ"));
        }
        System.out.println(git.getTitle() + " có " + git.getEnrolled() + " người");
    }
}
```

```text
Người 1: vào lớp
Người 2: vào lớp
Người 3: hết chỗ
Git có 2 người
```

Vì sao viết thế này?

- Bất biến: `0 <= enrolled <= maxStudents`. Chỉ `enroll()` đổi `enrolled`, và nó kiểm tra trước.
- Không có `setEnrolled`. Bên ngoài chỉ nói "cho thêm một người", không nói con số.
- `title` và `maxStudents` là `final`: không ai lỡ đổi, kể cả code trong lớp.
- `enroll()` trả về `boolean` vì hết chỗ là chuyện bình thường, chỗ gọi cần biết để báo cho người dùng.

## Cùng làm (We Do)

Yêu cầu: lớp `Thermostat` giữ nhiệt độ đặt trong khoảng 16 tới 30. Vượt khoảng thì giữ ở biên. Bên ngoài đọc
được nhiệt độ, không gán thẳng được.

Điền các chỗ trống. Gợi ý: cả constructor lẫn `change` đều phải giữ quy tắc, vậy nên viết quy tắc ở đâu?

```java
public class Thermostat {
    ____ int target;

    public Thermostat(int target) {
        this.target = ____;
    }

    public void change(int delta) {
        target = ____;
    }

    public int ____() {
        return target;
    }

    ____ static int clamp(int value) {
        return Math.max(16, Math.min(30, value));
    }
}
```

Đáp án, file `weDo/Thermostat.java`:

```java
public class Thermostat {
    private int target;

    public Thermostat(int target) {
        this.target = clamp(target);
    }

    public void change(int delta) {
        target = clamp(target + delta);
    }

    public int getTarget() {
        return target;
    }

    private static int clamp(int value) {
        return Math.max(16, Math.min(30, value));
    }
}
```

File `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Thermostat room = new Thermostat(28);
        room.change(1);
        System.out.println(room.getTarget());
        room.change(10);
        System.out.println(room.getTarget());
        System.out.println(new Thermostat(-3).getTarget());
    }
}
```

```text
29
30
16
```

`clamp` là `private` vì chỉ là chi tiết bên trong, và `static` vì không dùng trường nào.

## Tự làm (You Do)

1. **`youDo1/`** — lớp `Product` có tên (`final`) và giá. `changePrice(int newPrice)` bỏ qua giá không dương và
   trả về `false`. Từ 5000, đổi sang 6000 rồi -1. In kết quả từng lần và giá cuối. Kết quả: `true`, `false`,
   `6000`.
2. **`youDo2/`** — lớp `Password` nhận chuỗi, chỉ có `matches(String input)`, không có getter. Thử đúng và
   sai. Kết quả: `true`, `false`.
3. **`youDo3/`** — lớp `ScoreBoard` giữ mảng 3 điểm, có `add(int score)` và `getScores()` trả về **bản sao**
   (`scores.clone()`). Bên ngoài sửa mảng nhận được, điểm bên trong không đổi. Thêm 8, sửa bản sao thành 0, in
   điểm bên trong. Kết quả: `8`.

# Lỗi hay gặp

## 1. Truy cập trường `private` từ ngoài

Sai, file `brokenPrivate/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Course git = new Course();
        git.enrolled = -5;
    }
}

class Course {
    private int enrolled;
}
```

```text
error: enrolled has private access in Course
```

Vì sao: đúng là điều ta muốn chặn. Cách sửa: gọi phương thức của lớp. Đừng đổi trường thành `public` cho hết
lỗi.

## 2. Gán lại trường `final`

Sai, file `brokenFinal/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        new Course("Git").rename("Git nâng cao");
    }
}

class Course {
    private final String title;

    Course(String title) {
        this.title = title;
    }

    void rename(String newTitle) {
        title = newTitle;
    }
}
```

```text
error: cannot assign a value to final variable title
```

Vì sao: `final` chỉ gán một lần trong constructor. Cách sửa: nếu tên thật sự đổi được thì bỏ `final`; nếu không
thì bỏ `rename`.

## 3. Getter làm lộ mảng bên trong

Đoạn này chạy nhưng phá đóng gói, file `wrongLeak/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        ScoreBoard board = new ScoreBoard();
        board.getScores()[0] = -99;
        System.out.println(board.getScores()[0]);
    }
}

class ScoreBoard {
    private final int[] scores = {8, 9};

    int[] getScores() {
        return scores;
    }
}
```

```text
-99
```

Vì sao: getter trả về tham chiếu tới chính mảng bên trong. `private` và `final` không ngăn được. Cách sửa: trả
về `scores.clone()`, hoặc chỉ cho đọc từng phần tử qua `getScore(int index)`.

# Tóm tắt

- Trường `private`; mở `public` đúng những gì bên ngoài cần.
- Bất biến là điều luôn đúng; constructor và mọi phương thức sửa dữ liệu phải giữ nó.
- Thay setter bằng hành động có nghĩa (`enroll`, `changePrice`).
- `final` cho trường không đổi; trả về bản sao của mảng.

Bài tiếp theo: `015-mini-project-bank-account` — ghép lớp, constructor và đóng gói.
