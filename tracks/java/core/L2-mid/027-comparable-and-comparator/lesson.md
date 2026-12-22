---
title: "Sắp xếp đối tượng: Comparable và Comparator"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L2-mid/025-collections-framework
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/comparable-vs-comparator-explained-in-java/
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Comparator.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích ý nghĩa của số âm, 0 và số dương mà phép so sánh trả về.
2. Cho lớp của mình một thứ tự tự nhiên bằng `Comparable`.
3. Tạo nhiều cách sắp xếp bằng `Comparator`, ghép nhiều tiêu chí.
4. Chọn đúng giữa hai cách, và tránh lỗi tràn số khi so sánh.

# Giải thích

Java biết sắp số và chuỗi. Với `Product` hay `Student` thì nó không biết phải so cái gì. Mọi thuật toán sắp xếp chỉ hỏi một câu: "a so với b thế nào?", và nhận một số nguyên:

- **âm**: a đứng trước b;
- **0**: ngang nhau;
- **dương**: a đứng sau b.

Có hai nơi đặt câu trả lời:

| | `Comparable<T>` | `Comparator<T>` |
|---|---|---|
| Nằm ở đâu | **trong** lớp | **bên ngoài** lớp |
| Phương thức | `a.compareTo(b)` | `compare(a, b)` |
| Mấy cách sắp | một, gọi là thứ tự tự nhiên | bao nhiêu cũng được |
| Dùng khi | ai cũng đồng ý một thứ tự (phiên bản, ngày tháng) | tùy màn hình: theo giá, theo tên, theo điểm |

Hỏi: "nếu chỉ nói *sắp xếp các đối tượng này*, người khác có tự hiểu theo cái gì không?". Có thì dùng `Comparable`. Không thì dùng `Comparator`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự tự nhiên của phiên bản

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class Demo {
    static class Version implements Comparable<Version> {
        private final int major;
        private final int minor;

        Version(int major, int minor) {
            this.major = major;
            this.minor = minor;
        }

        @Override
        public int compareTo(Version other) {
            int byMajor = Integer.compare(major, other.major);
            return byMajor != 0 ? byMajor : Integer.compare(minor, other.minor);
        }

        @Override
        public String toString() {
            return major + "." + minor;
        }
    }

    public static void main(String[] args) {
        List<Version> versions = new ArrayList<>(List.of(new Version(1, 10), new Version(2, 0), new Version(1, 9)));
        Collections.sort(versions);
        System.out.println(versions + " mới nhất: " + Collections.max(versions));
        versions.sort(Comparator.reverseOrder());
        System.out.println(versions);
    }
}
```

Kết quả của `Demo.java`:

```
[1.9, 1.10, 2.0] mới nhất: 2.0
[2.0, 1.10, 1.9]
```

- So `major` trước; chỉ khi bằng nhau mới so `minor`.
- `1.10` đứng sau `1.9`, vì so số chứ không so chuỗi.
- Có `Comparable` thì `sort`, `max`, `TreeSet` đều dùng được ngay.

### Nhiều cách sắp cho cùng một lớp

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class ManyOrders {
    record Student(String name, int score, String city) {
        @Override
        public String toString() {
            return name + "(" + score + ")";
        }
    }

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>(List.of(
                new Student("Minh", 8, "Huế"),
                new Student("An", 9, null),
                new Student("Lan", 8, "Hà Nội")));

        students.sort(Comparator.comparingInt(Student::score).reversed().thenComparing(Student::name));
        System.out.println("điểm giảm, rồi tên: " + students);

        students.sort(Comparator.comparing(Student::city, Comparator.nullsLast(Comparator.naturalOrder())));
        System.out.println("thành phố, thiếu thì cuối: " + students);
    }
}
```

Kết quả của `ManyOrders.java`:

```
điểm giảm, rồi tên: [An(9), Lan(8), Minh(8)]
thành phố, thiếu thì cuối: [Minh(8), Lan(8), An(9)]
```

Đọc như một câu: "so theo điểm, đảo lại, rồi theo tên". `Student::score` là cách viết gọn của "lấy điểm của học sinh"; bài 028 giải thích. `nullsLast` cho biết phải đặt giá trị thiếu ở đâu, thay vì để `NullPointerException` xảy ra.

## Cùng làm (We Do): bán chạy nhất

Sắp sản phẩm bán nhiều đứng trước; bằng nhau thì rẻ hơn đứng trước:

```java
products.sort(Comparator
        .____(Product::sold)
        .____()
        .____(Product::price));
```

Gợi ý: `reversed()` đảo **toàn bộ** những gì đứng trước nó. Đặt nó ở cuối thì giá sẽ ra sao?

Đáp án (`WeDo.java`):

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class WeDo {
    record Product(String name, int price, int sold) {}

    public static void main(String[] args) {
        List<Product> products = new ArrayList<>(List.of(
                new Product("trà", 30, 5), new Product("bánh", 45, 9), new Product("sữa", 25, 9)));

        products.sort(Comparator.comparingInt(Product::sold).reversed().thenComparingInt(Product::price));
        for (Product product : products) {
            System.out.println(product.name() + " " + product.sold() + " " + product.price());
        }
    }
}
```

```
sữa 9 25
bánh 9 45
trà 5 30
```

Nếu `reversed()` nằm cuối, giá cũng bị đảo và món đắt đứng trước.

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. Hàng đợi công việc: ưu tiên cao trước; cùng mức thì việc tạo trước đứng trước. Truyền `Comparator` vào `PriorityQueue`.
2. Sắp tên theo bảng chữ cái tiếng Việt. Gợi ý: `Collator` là một `Comparator`.
3. Sắp cỡ áo theo S, M, L, XL. Gợi ý: so theo vị trí trong một danh sách.

```java
import java.text.Collator;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.PriorityQueue;

public class YouDo {
    record Task(String title, int priority, long createdAt) {}

    static final Comparator<Task> NEXT_TASK =
            Comparator.comparingInt(Task::priority).reversed().thenComparingLong(Task::createdAt);

    static List<String> sortVietnamese(List<String> names) {
        List<String> sorted = new ArrayList<>(names);
        sorted.sort(Collator.getInstance(Locale.of("vi")));
        return sorted;
    }

    public static void main(String[] args) {
        PriorityQueue<Task> queue = new PriorityQueue<>(NEXT_TASK);
        queue.add(new Task("viết tài liệu", 1, 100));
        queue.add(new Task("sửa lỗi thanh toán", 5, 300));
        queue.add(new Task("sửa lỗi đăng nhập", 5, 200));
        while (!queue.isEmpty()) {
            System.out.println(queue.poll().title());
        }

        List<String> names = List.of("Đức", "Ánh", "Bình", "An", "Dung");
        System.out.println("sort mặc định: " + names.stream().sorted().toList());
        System.out.println("tiếng Việt:    " + sortVietnamese(names));

        List<String> sizes = new ArrayList<>(List.of("L", "S", "XL", "M"));
        sizes.sort(Comparator.comparingInt(List.of("S", "M", "L", "XL")::indexOf));
        System.out.println(sizes);
    }
}
```

```
sửa lỗi đăng nhập
sửa lỗi thanh toán
viết tài liệu
sort mặc định: [An, Bình, Dung, Ánh, Đức]
tiếng Việt:    [An, Ánh, Bình, Dung, Đức]
[S, M, L, XL]
```

`sorted()` mặc định so mã ký tự nên `Ánh` và `Đức` nằm cuối.

# Lỗi hay gặp

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.TreeSet;

public class Misconceptions {
    record Product(String name, int price) {}

    public static void main(String[] args) {
        List<Integer> numbers = new ArrayList<>(List.of(2_000_000_000, -2_000_000_000, 1));
        numbers.sort((a, b) -> a - b);
        System.out.println("a - b bị tràn: " + numbers);
        numbers.sort(Integer::compare);
        System.out.println("Integer.compare: " + numbers);

        TreeSet<Product> byPrice = new TreeSet<>(Comparator.comparingInt(Product::price));
        byPrice.add(new Product("trà", 30));
        byPrice.add(new Product("cà phê", 30));
        System.out.println("TreeSet coi bằng nhau là trùng: " + byPrice.size());

        try {
            new TreeSet<Object>().add(new Object());
        } catch (ClassCastException error) {
            System.out.println("không biết so sánh: " + error.getClass().getSimpleName());
        }
    }
}
```

Kết quả của `Misconceptions.java`:

```
a - b bị tràn: [2000000000, -2000000000, 1]
Integer.compare: [-2000000000, 1, 2000000000]
TreeSet coi bằng nhau là trùng: 1
không biết so sánh: ClassCastException
```

1. **So bằng phép trừ `a - b`.** Hai số xa nhau thì phép trừ tràn và đổi dấu, nên thứ tự sai. Dùng `Integer.compare` hoặc `comparingInt`.
2. **`TreeSet` làm mất phần tử.** Nó coi hai phần tử có kết quả so sánh bằng 0 là **trùng**. Thêm tiêu chí phụ (`thenComparing(Product::name)`) để phân biệt.
3. **Bỏ đối tượng không biết so sánh vào `TreeSet` hoặc `TreeMap`.** Lỗi chỉ hiện khi chạy.
4. **Gọi `Collections.sort` cho lớp chưa có `Comparable`.** `BrokenSort.java` bị trình biên dịch chặn; thông báo dài nhưng ý chính nằm ở dòng nói `Product` không khớp với `Comparable`:

```
BrokenSort.java:10: error: no suitable method found for sort(List<Product>)
        Collections.sort(products);
                   ^
    method Collections.<T#1>sort(List<T#1>) is not applicable
      (inference variable T#1 has incompatible bounds
        equality constraints: Product
        upper bounds: Comparable<? super T#1>)
    method Collections.<T#2>sort(List<T#2>,Comparator<? super T#2>) is not applicable
      (cannot infer type-variable(s) T#2
        (actual and formal argument lists differ in length))
  where T#1,T#2 are type-variables:
    T#1 extends Comparable<? super T#1> declared in method <T#1>sort(List<T#1>)
    T#2 extends Object declared in method <T#2>sort(List<T#2>,Comparator<? super T#2>)
1 error
error: compilation failed
```

5. **`compareTo` không nhất quán với `equals`.** Nên có `a.compareTo(b) == 0` đúng khi `a.equals(b)`; nếu không, `TreeSet` và `HashSet` sẽ cho hai kết quả khác nhau trên cùng dữ liệu.

# Tóm tắt

- Âm là trước, 0 là ngang, dương là sau.
- `Comparable` cho một thứ tự hiển nhiên; `Comparator` cho các thứ tự tùy lúc.
- Ghép bằng `comparing`, `reversed`, `thenComparing`; `reversed` đảo mọi thứ trước nó.
- Không so bằng phép trừ.
- `TreeSet` dùng phép so sánh để quyết định trùng.

Bài tiếp theo: `028-lambdas`, cú pháp `x -> ...` và `Student::score` đã dùng ở trên.
