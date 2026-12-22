---
title: "ArrayList: danh sách co giãn được"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L0-beginner/009-arrays
  - tracks/java/core/L1-junior/017-polymorphism
status: verified
scene3d: null
sources:
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayList.html  # add, get, remove, sửa khi đang duyệt
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html  # List.of, sort, removeIf
  - https://dev.java/learn/api/collections-framework/lists/  # dùng List
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo `ArrayList`, thêm, đọc, sửa, xóa và duyệt phần tử.
- Sắp xếp danh sách theo thứ tự tự nhiên và theo một thuộc tính.
- Giải thích `<Integer>` và vì sao không viết `<int>`.
- Tránh lỗi xóa nhầm vị trí và lỗi sửa danh sách khi đang duyệt.

# Giải thích

Mảng (bài 009) phải biết trước số phần tử. `ParkingLot` ở bài 016 vì thế phải tự giữ biến `count` và báo đầy.
**`ArrayList`** là danh sách tự lo việc đó: thêm bao nhiêu cũng được.

## 1. Tạo và kiểu phần tử

```java
List<String> names = new ArrayList<>();
```

`<String>` nói danh sách chỉ chứa chuỗi; thêm số vào là lỗi biên dịch. Bên phải ghi `<>` là đủ, Java tự suy ra. Biến khai
báo kiểu `List` là kiểu chung của mọi loại danh sách; đây là đa hình của bài 017, bài 021 sẽ nói kỹ.

Trong `< >` phải là lớp, không phải kiểu nguyên thủy. Dùng `Integer`, `Double`, `Boolean` thay cho `int`, `double`,
`boolean`. Java tự chuyển qua lại khi thêm và lấy ra.

## 2. Thao tác chính

| Việc | Mảng | `ArrayList` |
|---|---|---|
| Số phần tử | `a.length` | `list.size()` |
| Đọc | `a[i]` | `list.get(i)` |
| Sửa | `a[i] = x` | `list.set(i, x)` |
| Thêm cuối | không được | `list.add(x)` |
| Chèn giữa | không được | `list.add(i, x)` |
| Xóa | không được | `list.remove(i)` hoặc `list.remove(x)` |
| Có chứa? | tự duyệt | `list.contains(x)` |

`println(list)` in đẹp sẵn: `[Lan, Minh]`. `List.of("a", "b")` tạo nhanh một danh sách **không sửa được**.

## 3. Sắp xếp

- `list.sort(null)`: thứ tự tự nhiên, số tăng dần, chuỗi theo mã ký tự.
- `list.sort(Comparator.comparing(Student::getScore))`: theo một thuộc tính. `Student::getScore` nghĩa là "dùng phương
  thức `getScore` của mỗi phần tử để so". Thêm `.reversed()` để đảo chiều. Bài L2 đi sâu phần này.

## 4. Bên trong, nói ngắn

`ArrayList` giữ một mảng. Hết chỗ thì tạo mảng lớn hơn và chép sang. Vì vậy đọc theo vị trí và thêm ở cuối rất nhanh, còn
chèn hay xóa ở đầu thì phải dời mọi phần tử phía sau.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/Student.java`:

```java
public class Student {
    private final String name;
    private final double score;

    public Student(String name, double score) {
        this.name = name;
        this.score = score;
    }

    public String getName() {
        return name;
    }

    public double getScore() {
        return score;
    }

    @Override
    public String toString() {
        return name + " " + score;
    }
}
```

File `demo/Main.java`:

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();
        students.add(new Student("Minh", 7.5));
        students.add(new Student("Lan", 9));
        students.add(new Student("Hoa", 4));
        System.out.println(students);

        students.sort(Comparator.comparing(Student::getScore).reversed());
        System.out.println("Cao nhất: " + students.get(0));

        students.removeIf(student -> student.getScore() < 5);
        double sum = 0;
        for (Student student : students) {
            sum += student.getScore();
        }
        System.out.println(students.size() + " bạn đạt, trung bình " + sum / students.size());
    }
}
```

```text
[Minh 7.5, Lan 9.0, Hoa 4.0]
Cao nhất: Lan 9.0
2 bạn đạt, trung bình 8.25
```

Vì sao viết thế này?

- Không cần biết trước có bao nhiêu học sinh.
- `println(students)` đẹp được là nhờ `Student` có `toString()`.
- Sắp giảm dần rồi `get(0)` là người cao nhất.
- `removeIf(...)` xóa mọi phần tử thỏa điều kiện. `student -> student.getScore() < 5` là một hàm viết tại chỗ (lambda),
  nhận một học sinh, trả về `true` nếu cần xóa. Tự xóa trong vòng `for` sẽ gặp lỗi số 2.

## Cùng làm (We Do): giỏ hàng

Yêu cầu: thêm món vào giỏ, trùng tên thì không thêm. In giỏ theo bảng chữ cái, rồi xóa món đầu tiên.

Điền các chỗ trống. Gợi ý: phương thức nào trả lời câu "đã có chưa?"

```java
List<____> cart = new ArrayList<>();
for (String item : new String[] {"sữa", "bánh", "sữa", "trà"}) {
    if (____) {
        cart.add(item);
    }
}
cart.____;
System.out.println(cart);
cart.____;
System.out.println(cart + " còn " + ____);
```

Đáp án, file `weDo/Main.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> cart = new ArrayList<>();
        for (String item : new String[] {"sữa", "bánh", "sữa", "trà"}) {
            if (!cart.contains(item)) {
                cart.add(item);
            }
        }
        cart.sort(null);
        System.out.println(cart);
        cart.remove(0);
        System.out.println(cart + " còn " + cart.size());
    }
}
```

```text
[bánh, sữa, trà]
[sữa, trà] còn 2
```

Sau `remove(0)`, các phần tử sau dồn lên: `sữa` từ vị trí 1 thành 0.

## Tự làm (You Do)

1. **`youDo1/`** — tạo `List<Integer>` với 5, 2, 9; in tổng và số lớn nhất bằng một vòng lặp. Kết quả: `16`, `9`.
2. **`youDo2/`** — viết `static List<Integer> evens(List<Integer> numbers)` trả về danh sách **mới** chỉ gồm số chẵn. Thử
   với `List.of(1, 2, 3, 4)`. Kết quả: `[2, 4]`.
3. **`youDo3/`** — viết lại `ParkingLot` bằng `ArrayList<String>` biển số, có `park`, `leave`, và `isParked`. Gửi `A`,
   `B`; `A` rời đi. In `isParked("A")`, `isParked("B")`. Kết quả: `false`, `true`.
4. **`youDo4/`** — xếp `List<String>` theo độ dài, dùng `Comparator.comparing(String::length)`. Với `chuối`, `ổi`, `cam`.
   Kết quả: `[ổi, cam, chuối]`.

# Lỗi hay gặp

## 1. `remove` nhầm giữa vị trí và giá trị

Đoạn này chạy nhưng xóa sai, file `wrongRemove/Main.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> numbers = new ArrayList<>(List.of(5, 1, 7));
        numbers.remove(1);
        System.out.println(numbers);
        numbers.remove(Integer.valueOf(7));
        System.out.println(numbers);
    }
}
```

```text
[5, 7]
[5]
```

Vì sao: `remove(1)` với `int` hiểu là **vị trí** 1; tình cờ ở đây cũng xóa số 1, nhưng `remove(7)` thì báo vượt biên. Cách
sửa: xóa theo giá trị thì viết `Integer.valueOf(7)`.

## 2. Xóa khi đang duyệt

Sai, file `brokenConcurrent/Main.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Lan", "Minh", "Hoa"));
        for (String name : names) {
            if (name.equals("Lan")) {
                names.remove(name);
            }
        }
    }
}
```

```text
java.util.ConcurrentModificationException
```

Vì sao: vòng `for` đang đi trên danh sách thì danh sách đổi. Cách sửa: `names.removeIf(name -> name.equals("Lan"));`.

## 3. Sửa danh sách tạo bằng `List.of`

Sai, file `brokenImmutable/Main.java`:

```java
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> names = List.of("Lan", "Minh");
        names.add("Hoa");
    }
}
```

```text
java.lang.UnsupportedOperationException
```

Vì sao: `List.of` tạo danh sách cố định, hợp cho dữ liệu không đổi. Cách sửa: `new ArrayList<>(List.of("Lan", "Minh"))`.

## 4. Vượt chỉ số

Sai, file `brokenIndex/Main.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>();
        names.add("Lan");
        System.out.println(names.get(1));
    }
}
```

```text
java.lang.IndexOutOfBoundsException: Index 1 out of bounds for length 1
```

Vì sao: một phần tử thì chỉ có vị trí 0. Cách sửa: vòng lặp dừng ở `i < names.size()`, hoặc dùng `for (String name : names)`.

# Tóm tắt

- `List<Kiểu> x = new ArrayList<>()`; kiểu nguyên thủy thì dùng `Integer`, `Double`.
- `add`, `get`, `set`, `remove`, `contains`, `size`; `println` in được ngay.
- `sort(null)` hoặc `sort(Comparator.comparing(...))`.
- Xóa có điều kiện bằng `removeIf`, không xóa trong vòng `for`.

Bài tiếp theo: `019-hashmap` — tìm theo tên thay vì theo vị trí.
