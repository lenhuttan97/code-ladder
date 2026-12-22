---
title: "Generics: một lớp, nhiều kiểu, vẫn an toàn"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L2-mid/025-collections-framework
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/generics-in-java/
  - https://docs.oracle.com/javase/tutorial/java/generics/index.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích generics chuyển lỗi sai kiểu từ lúc chạy sang lúc biên dịch thế nào.
2. Viết lớp generic và phương thức generic.
3. Giới hạn kiểu bằng `extends` khi cần gọi phương thức của nó.
4. Đọc `? extends T` và `? super T` trong thư viện, và biết khi nào dùng.

# Giải thích

Bài 025 viết `List<String>` ở khắp nơi. Phần trong `< >` là **tham số kiểu**: bạn viết lớp một lần với một kiểu chưa biết tên là `T`, và người dùng quyết định `T` là gì.

Không có generics, hộp đựng phải chứa `Object`. Lúc lấy ra bạn phải ép kiểu, và ép sai thì chương trình nổ khi đang chạy. Có generics, **trình biên dịch** kiểm tra giúp.

Tên thường gặp: `T` (type), `E` (element), `K` và `V` (key, value), `R` (result).

## Ba chỗ dùng

- Lớp: `class Box<T> { ... }`
- Phương thức: `static <T> T last(List<T> items)`. Phần `<T>` đứng **trước** kiểu trả về là chỗ khai báo.
- Giới hạn: `<T extends Comparable<T>>` nghĩa là "chỉ nhận kiểu biết so sánh với chính nó".

# Ví dụ

## Ví dụ mẫu (I Do)

### Lớp và phương thức generic

```java
import java.util.List;
import java.util.function.Function;

public class Demo {
    static class Box<T> {
        private final T content;

        Box(T content) {
            this.content = content;
        }

        T open() {
            return content;
        }

        <R> Box<R> map(Function<T, R> change) {
            return new Box<>(change.apply(content));
        }
    }

    static <T> T last(List<T> items) {
        if (items.isEmpty()) {
            throw new IllegalArgumentException("danh sách rỗng");
        }
        return items.get(items.size() - 1);
    }

    public static void main(String[] args) {
        Box<String> name = new Box<>("Lan");
        String text = name.open();
        int length = name.map(String::length).open();
        System.out.println(text + " " + length);

        String city = last(List.of("Huế", "Đà Nẵng"));
        int number = last(List.of(3, 5, 8));
        System.out.println(city + " " + number);
    }
}
```

Kết quả của `Demo.java`:

```
Lan 3
Đà Nẵng 8
```

- `name.open()` trả về `String`, không phải ép kiểu.
- `map` khai báo thêm kiểu `R` của riêng nó: hộp chữ thành hộp số.
- `last` dùng cho mọi loại danh sách. Trình biên dịch tự suy ra `T` từ tham số.

### Cần so sánh thì phải giới hạn

```java
import java.util.List;

public class Bounded {
    static <T extends Comparable<T>> T largest(List<T> items) {
        T best = items.get(0);
        for (T item : items) {
            if (item.compareTo(best) > 0) {
                best = item;
            }
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(largest(List.of(3, 9, 4)));
        System.out.println(largest(List.of("cam", "xoài", "bưởi")));
    }
}
```

Kết quả của `Bounded.java`:

```
9
xoài
```

Bỏ phần `extends Comparable<T>` thì `item.compareTo(...)` không biên dịch được, vì `T` có thể là bất cứ thứ gì.

### `? extends` và `? super`

`List<Integer>` **không phải** là `List<Number>`, dù `Integer` là `Number`. Nếu được phép, ta đã thêm được số `3.14` vào danh sách số nguyên. `BrokenInvariance.java` thử làm vậy:

```
BrokenInvariance.java:7: error: incompatible types: List<Integer> cannot be converted to List<Number>
        List<Number> numbers = integers;
                               ^
1 error
error: compilation failed
```

Dấu hỏi nới lỏng quy tắc đó, mỗi loại cho một chiều:

```java
import java.util.ArrayList;
import java.util.Collection;
import java.util.List;

public class Wildcards {
    static double sum(Collection<? extends Number> numbers) {
        double total = 0;
        for (Number number : numbers) {
            total += number.doubleValue();
        }
        return total;
    }

    static void addSamples(Collection<? super Integer> target) {
        target.add(1);
        target.add(2);
    }

    public static void main(String[] args) {
        System.out.println(sum(List.of(1, 2)) + " " + sum(List.of(1.5, 2.5)));

        List<Number> numbers = new ArrayList<>(List.of(0.5));
        List<Object> anything = new ArrayList<>(List.of("x"));
        addSamples(numbers);
        addSamples(anything);
        System.out.println(numbers + " " + anything);
    }
}
```

Kết quả của `Wildcards.java`:

```
3.0 4.0
[0.5, 1, 2] [x, 1, 2]
```

| Viết | Bạn được | Dùng khi tham số |
|---|---|---|
| `? extends Number` | **đọc** ra `Number` | cung cấp dữ liệu |
| `? super Integer` | **ghi** `Integer` vào | nhận dữ liệu |

Khi vừa đọc vừa ghi thì dùng đúng kiểu, không dấu hỏi.

## Cùng làm (We Do): cặp giá trị

```java
record Pair<____>(A first, B second) {
    Pair<____> swap() {
        return new Pair<>(____, ____);
    }
}

Pair<String, Integer> score = new Pair<>("Lan", 9);
int points = score.second();
```

Gợi ý: sau khi đổi chỗ, phần tử đầu có kiểu gì? (`record` là lớp dữ liệu ngắn gọn, học ở bài 030.)

Đáp án (`WeDo.java`):

```java
public class WeDo {
    record Pair<A, B>(A first, B second) {
        Pair<B, A> swap() {
            return new Pair<>(second, first);
        }
    }

    public static void main(String[] args) {
        Pair<String, Integer> score = new Pair<>("Lan", 9);
        int points = score.second();
        System.out.println(points + " " + score.swap().second());
    }
}
```

```
9 Lan
```

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `Stack<T>` có `push` và `pop`; `pop` khi rỗng thì ném `NoSuchElementException`.
2. `indexBy(values, getKey)`: trả về `Map` tra theo khóa; hai phần tử trùng khóa thì báo lỗi.
3. `isSorted(items)`: danh sách đã tăng dần chưa? Kiểu cần giới hạn gì?

```java
import java.util.ArrayList;
import java.util.Collection;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.NoSuchElementException;
import java.util.function.Function;

public class YouDo {
    static class Stack<T> {
        private final List<T> items = new ArrayList<>();

        void push(T item) {
            items.add(item);
        }

        T pop() {
            if (items.isEmpty()) {
                throw new NoSuchElementException("stack rỗng");
            }
            return items.remove(items.size() - 1);
        }
    }

    static <K, V> Map<K, V> indexBy(Collection<V> values, Function<? super V, ? extends K> getKey) {
        Map<K, V> index = new HashMap<>();
        for (V value : values) {
            V previous = index.put(getKey.apply(value), value);
            if (previous != null) {
                throw new IllegalArgumentException("trùng khóa: " + previous + " và " + value);
            }
        }
        return index;
    }

    static <T extends Comparable<? super T>> boolean isSorted(List<T> items) {
        for (int i = 1; i < items.size(); i++) {
            if (items.get(i - 1).compareTo(items.get(i)) > 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        Stack<String> stack = new Stack<>();
        stack.push("a");
        stack.push("b");
        System.out.println(stack.pop() + stack.pop());

        System.out.println(indexBy(List.of("trà", "bánh"), String::length).get(4));
        try {
            indexBy(List.of("trà", "sữa"), String::length);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
        System.out.println(isSorted(List.of(1, 2, 2)) + " " + isSorted(List.of("b", "a")));
    }
}
```

```
ba
bánh
trùng khóa: trà và sữa
true false
```

# Lỗi hay gặp

1. **Thêm sai kiểu** (`BrokenRawList.java`). Đây là lỗi *tốt*: bị chặn trước khi chạy.

```
BrokenRawList.java:8: error: no suitable method found for add(int)
        names.add(42);
             ^
    method List.add(String) is not applicable
      (argument mismatch; int cannot be converted to String)
    method List.add(int,String) is not applicable
      (actual and formal argument lists differ in length)
1 error
error: compilation failed
```

2. **Bỏ trống `< >`** (raw type). `List raw = names` tắt mọi kiểm tra. `Erasure.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class Erasure {
    @SuppressWarnings({"rawtypes", "unchecked"})
    public static void main(String[] args) {
        System.out.println(new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass());

        List<String> names = new ArrayList<>();
        List raw = names;
        raw.add(42);
        System.out.println("đã thêm được số vào List<String>: " + names);
        try {
            String first = names.get(0);
            System.out.println(first);
        } catch (ClassCastException error) {
            System.out.println("nổ ở chỗ khác: " + error.getClass().getSimpleName());
        }
    }
}
```

```
true
đã thêm được số vào List<String>: [42]
nổ ở chỗ khác: ClassCastException
```

   Số 42 lọt vào, và lỗi chỉ nổ ở nơi **đọc**, có thể rất xa. Đừng dùng raw type, và đọc cảnh báo `unchecked` thay vì tắt nó.

3. **Hỏi kiểu lúc chạy.** Dòng đầu của `Erasure.java` in `true`: lúc chạy Java đã **xóa** tham số kiểu. Vì vậy không viết được `new T()`, `item instanceof T`, hay `T[]` trực tiếp.
4. **Generic hóa mọi thứ.** Phương thức chỉ dùng với `Order` thì cứ viết `Order`. Thêm `<T>` khi thật sự có từ hai kiểu trở lên cần dùng.

# Tóm tắt

- Tham số kiểu giúp trình biên dịch kiểm tra, không phải ép kiểu.
- Phương thức generic khai báo `<T>` trước kiểu trả về.
- `T extends X` khi cần gọi phương thức của `X`.
- `List<Integer>` không phải là `List<Number>`; đọc thì `? extends`, ghi thì `? super`.
- Lúc chạy, tham số kiểu không còn.

Bài tiếp theo: `027-comparable-and-comparator`, dạy Java cách sắp xếp đối tượng của bạn.
