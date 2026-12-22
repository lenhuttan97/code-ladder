---
title: "Stream và Optional: dây chuyền xử lý dữ liệu"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L2-mid/028-lambdas
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/functional-programming-in-java
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/package-summary.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Optional.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lại vòng lặp lọc, biến đổi, gom thành một pipeline.
2. Phân biệt bước trung gian với bước cuối, và giải thích vì sao stream "lười".
3. Gom nhóm và đếm bằng `Collectors`.
4. Dùng `Optional` cho kết quả có thể vắng mặt, thay cho `null`.

# Giải thích

Bài 028 ghép các hành vi nhỏ. **Stream** cho chúng một dây chuyền: dữ liệu đi qua từng trạm, mỗi trạm làm một việc.

```text
orders.stream()  ──> filter ──> sorted ──> map ──> toList
   nguồn             └──── trung gian ─────┘       cuối
```

- **Trung gian** (`filter`, `map`, `sorted`, `distinct`, `limit`, `flatMap`): trả về stream khác, **chưa chạy gì**.
- **Cuối** (`toList`, `sum`, `count`, `findFirst`, `collect`, `forEach`): kéo dữ liệu qua và cho ra kết quả. Mỗi stream chỉ có một lần.

Stream không chứa dữ liệu và không sửa nguồn. Nó mô tả một phép tính.

## Optional

Phương thức tìm kiếm có thể không tìm thấy. Trả về `null` thì người gọi rất dễ quên kiểm tra. `Optional<User>` là cái hộp có thể rỗng, và **kiểu trả về** nói rõ điều đó. Người gọi buộc phải quyết định: rỗng thì sao?

# Ví dụ

## Ví dụ mẫu (I Do)

### Cùng một việc, hai cách viết

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class Demo {
    record Order(String customer, int total, boolean paid) {}

    static final List<Order> ORDERS = List.of(
            new Order("Lan", 120, true), new Order("Minh", 80, false),
            new Order("Hoa", 200, true), new Order("Lan", 45, true));

    public static void main(String[] args) {
        List<Order> kept = new ArrayList<>();
        for (Order order : ORDERS) {
            if (order.paid()) {
                kept.add(order);
            }
        }
        kept.sort(Comparator.comparingInt(Order::total).reversed());
        List<String> names = new ArrayList<>();
        for (Order order : kept) {
            names.add(order.customer());
        }
        System.out.println("vòng lặp: " + names);

        System.out.println("stream:   " + ORDERS.stream()
                .filter(Order::paid)
                .sorted(Comparator.comparingInt(Order::total).reversed())
                .map(Order::customer)
                .toList());

        System.out.println("tổng đã trả: " + ORDERS.stream().filter(Order::paid).mapToInt(Order::total).sum());
    }
}
```

Kết quả của `Demo.java`:

```
vòng lặp: [Hoa, Lan, Lan]
stream:   [Hoa, Lan, Lan]
tổng đã trả: 365
```

Bản stream đọc như câu yêu cầu: "đơn đã trả, sắp giảm theo tổng, lấy tên khách". `mapToInt` chuyển sang `IntStream`, nơi có `sum`, `average`, `max`.

### Gom nhóm

```java
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public class Collecting {
    record Order(String customer, int total, boolean paid) {}

    public static void main(String[] args) {
        List<Order> orders = List.of(
                new Order("Lan", 120, true), new Order("Minh", 80, false),
                new Order("Hoa", 200, true), new Order("Lan", 45, true));

        Map<String, Integer> spending = orders.stream()
                .collect(Collectors.groupingBy(Order::customer, TreeMap::new, Collectors.summingInt(Order::total)));
        System.out.println(spending);

        Map<Boolean, Long> counts = orders.stream()
                .collect(Collectors.partitioningBy(Order::paid, Collectors.counting()));
        System.out.println(counts);

        System.out.println(orders.stream().map(Order::customer).distinct().collect(Collectors.joining(", ", "[", "]")));
    }
}
```

Kết quả của `Collecting.java`:

```
{Hoa=200, Lan=165, Minh=80}
{false=1, true=3}
[Lan, Minh, Hoa]
```

`groupingBy(khóa, loại Map, việc làm với mỗi nhóm)`. Đây là `GROUP BY` của SQL, viết bằng Java.

### Lười, và dừng sớm

```java
import java.util.List;
import java.util.stream.Stream;

public class Lazy {
    public static void main(String[] args) {
        Stream<Integer> pipeline = List.of(1, 2, 3, 4, 5).stream()
                .peek(n -> System.out.println("  xét " + n))
                .filter(n -> n % 2 == 0)
                .map(n -> n * 10);
        System.out.println("đã dựng dây chuyền");
        System.out.println("đầu tiên: " + pipeline.findFirst().orElseThrow());

        System.out.println(Stream.iterate(1, n -> n * 2).limit(8).toList());
    }
}
```

Kết quả của `Lazy.java`:

```
đã dựng dây chuyền
  xét 1
  xét 2
đầu tiên: 20
[1, 2, 4, 8, 16, 32, 64, 128]
```

- `đã dựng dây chuyền` in **trước** mọi dòng `xét`: chưa có bước cuối thì chưa có gì chạy.
- Chỉ xét 1 và 2. `findFirst` có đáp án là dừng, không xét 3, 4, 5.
- Từng phần tử đi **hết** dây chuyền rồi mới tới phần tử sau. Nhờ vậy dãy vô hạn `iterate` cộng `limit` chạy được.

### Optional

```java
import java.util.List;
import java.util.Optional;

public class Optionals {
    record User(int id, String name, String email) {}

    static final List<User> USERS = List.of(new User(1, "Lan", "lan@example.com"), new User(2, "Minh", null));

    static Optional<User> findUser(int id) {
        return USERS.stream().filter(user -> user.id() == id).findFirst();
    }

    static String emailDomain(int id) {
        return findUser(id)
                .map(User::email)
                .map(email -> email.substring(email.indexOf('@') + 1))
                .orElse("không có");
    }

    public static void main(String[] args) {
        System.out.println(emailDomain(1) + " | " + emailDomain(2) + " | " + emailDomain(9));
        findUser(1).ifPresent(user -> System.out.println("chào " + user.name()));
        try {
            findUser(9).orElseThrow(() -> new IllegalArgumentException("không có người dùng 9"));
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
    }
}
```

Kết quả của `Optionals.java`:

```
example.com | không có | không có
chào Lan
không có người dùng 9
```

`map` trên hộp rỗng cho hộp rỗng, và `map` mà trả về `null` cũng cho hộp rỗng. Người dùng 2 không có email, người dùng 9 không tồn tại; cùng một chuỗi lệnh xử lý cả hai mà không có câu `if` nào.

## Cùng làm (We Do): học sinh đạt

```java
List<String> passed = students.stream()
        .____(student -> student.score() >= 5)
        .____(Student::name)
        .sorted()
        .____();
double average = students.stream()
        .____(Student::score)
        .average()
        .____(0);
```

Gợi ý: `average()` trên danh sách rỗng không có đáp án, vậy nó trả về kiểu gì?

Đáp án (`WeDo.java`):

```java
import java.util.List;

public class WeDo {
    record Student(String name, double score) {}

    public static void main(String[] args) {
        List<Student> students = List.of(new Student("Lan", 9), new Student("Minh", 4.5), new Student("Hoa", 7.5));

        List<String> passed = students.stream()
                .filter(student -> student.score() >= 5)
                .map(Student::name)
                .sorted()
                .toList();
        double average = students.stream().mapToDouble(Student::score).average().orElse(0);

        System.out.println(passed + " " + average);
    }
}
```

```
[Hoa, Lan] 7.0
```

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `topWords(text, count)`: các từ xuất hiện nhiều nhất; bằng nhau thì theo bảng chữ cái.
2. `productsSold(orders)`: mỗi đơn có nhiều sản phẩm. Trả về mọi sản phẩm đã bán, không trùng, đã sắp. Gợi ý: `flatMap` trải phẳng danh sách lồng nhau.
3. `longest(words)`: từ dài nhất. Danh sách rỗng thì trả về gì?

```java
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.stream.Collectors;

public class YouDo {
    static List<Map.Entry<String, Long>> topWords(String text, int count) {
        Map<String, Long> counts = Arrays.stream(text.toLowerCase().split("\\s+"))
                .filter(word -> !word.isBlank())
                .collect(Collectors.groupingBy(word -> word, Collectors.counting()));
        return counts.entrySet().stream()
                .sorted(Map.Entry.<String, Long>comparingByValue(Comparator.reverseOrder())
                        .thenComparing(Map.Entry.comparingByKey()))
                .limit(count)
                .toList();
    }

    record Order(String id, List<String> products) {}

    static List<String> productsSold(List<Order> orders) {
        return orders.stream().flatMap(order -> order.products().stream()).distinct().sorted().toList();
    }

    static Optional<String> longest(List<String> words) {
        return words.stream().max(Comparator.comparingInt(String::length));
    }

    public static void main(String[] args) {
        System.out.println(topWords("một hai một ba hai một", 2));
        System.out.println(productsSold(List.of(
                new Order("1", List.of("trà", "bánh")), new Order("2", List.of("trà", "sữa")))));
        System.out.println(longest(List.of("cam", "xoài")) + " " + longest(List.of()));
    }
}
```

```
[một=3, hai=2]
[bánh, sữa, trà]
Optional[xoài] Optional.empty
```

## Khi nào không dùng stream?

Khi cần `break` phức tạp, sửa nhiều biến cùng lúc, xử lý lỗi checked, hoặc khi vòng lặp ba dòng dễ đọc hơn. Stream không tự nhanh hơn. Đừng thêm `parallelStream()` nếu chưa đo.

# Lỗi hay gặp

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public class Misconceptions {
    static void attempt(String label, Runnable action) {
        try {
            action.run();
        } catch (RuntimeException error) {
            System.out.println(label + ": " + error.getClass().getSimpleName() + ": " + error.getMessage());
        }
    }

    public static void main(String[] args) {
        Stream<String> words = Stream.of("a", "b");
        words.count();
        attempt("dùng lại stream", words::count);

        attempt("toMap trùng khóa", () -> Stream.of("an", "bo").collect(Collectors.toMap(String::length, word -> word)));
        attempt("Optional.get khi rỗng", () -> Optional.empty().get());
        attempt("sửa kết quả của toList()", () -> Stream.of(1).toList().add(2));

        List<Integer> seen = new ArrayList<>();
        List.of(1, 2, 3).stream().map(seen::add);
        System.out.println("không có bước cuối thì không chạy: " + seen);
    }
}
```

Kết quả của `Misconceptions.java`:

```
dùng lại stream: IllegalStateException: stream has already been operated upon or closed
toMap trùng khóa: IllegalStateException: Duplicate key 2 (attempted merging values an and bo)
Optional.get khi rỗng: NoSuchElementException: No value present
sửa kết quả của toList(): UnsupportedOperationException: null
không có bước cuối thì không chạy: []
```

1. **Dùng một stream hai lần.** Gọi `.stream()` lại từ danh sách.
2. **`toMap` với khóa trùng.** Truyền thêm hàm quyết định giữ cái nào: `toMap(k, v, (cũ, mới) -> mới)`, hoặc dùng `groupingBy`.
3. **`Optional.get()` không kiểm tra.** Chẳng khác gì `NullPointerException`. Dùng `orElse`, `orElseThrow`, `ifPresent`.
4. **Sửa danh sách từ `toList()`.** Nó không sửa được. Cần sửa thì `collect(Collectors.toCollection(ArrayList::new))`.
5. **Quên bước cuối.** Danh sách `seen` rỗng: không có gì chạy cả, và không có cảnh báo.
6. **Dùng `Optional` làm trường của lớp hoặc tham số.** Nó sinh ra cho **kiểu trả về**. Danh sách không có gì thì trả về danh sách rỗng, không phải `Optional<List>`.

# Tóm tắt

- Nguồn, các bước trung gian, một bước cuối.
- Lười: chỉ chạy khi có bước cuối, và dừng ngay khi đủ.
- `groupingBy` để gom nhóm, `flatMap` để trải phẳng, `mapToInt` để tính số.
- `Optional` nói rõ "có thể không có" ngay trong kiểu trả về.

Bài tiếp theo: `030-records`, lớp dữ liệu một dòng mà các ví dụ này đã dùng.
