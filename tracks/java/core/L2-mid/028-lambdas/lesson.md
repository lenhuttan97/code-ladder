---
title: "Lambda: truyền hành vi như truyền dữ liệu"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L2-mid/026-generics
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/functional-programming-in-java
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/package-summary.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lại một lớp vô danh thành lambda.
2. Nói được functional interface là gì, và chọn đúng giữa `Predicate`, `Function`, `Consumer`, `Supplier`.
3. Viết phương thức nhận hành vi làm tham số.
4. Dùng method reference khi nó dễ đọc hơn, và sửa lỗi "effectively final".

# Giải thích

Bài 027 truyền `Student::score` vào `comparing`. Bạn đã truyền một **hành vi** cho phương thức khác. Trước Java 8, muốn làm vậy phải viết cả một lớp vô danh dài năm dòng.

**Lambda** là cách viết gọn cho một đối tượng chỉ có **một** hành vi:

```text
word -> word.contains(" ")
 │       └─ thân: một biểu thức, giá trị của nó được trả về
 └─ tham số
```

Thân nhiều dòng thì dùng `{ }` và phải viết `return`. Nhiều tham số thì có ngoặc: `(a, b) -> a + b`. Không có tham số: `() -> ...`.

## Functional interface

Lambda không tự có kiểu. Nó phải được gán vào một **functional interface**, tức interface có đúng **một** phương thức trừu tượng. Tham số và kiểu trả về lấy từ phương thức đó. Thư viện có sẵn các loại hay dùng:

| Interface | Phương thức | Ý nghĩa |
|---|---|---|
| `Predicate<T>` | `test(T)` trả về `boolean` | giữ hay bỏ? |
| `Function<T, R>` | `apply(T)` trả về `R` | biến T thành R |
| `Consumer<T>` | `accept(T)` | làm gì đó, không trả về |
| `Supplier<T>` | `get()` | tạo ra T khi được hỏi |
| `UnaryOperator<T>` | `apply(T)` trả về `T` | biến T thành T |

Có các bản cho kiểu nguyên thủy như `IntPredicate`, `ToIntFunction<T>`, để không phải đóng gói số.

## Method reference

Khi lambda chỉ gọi đúng một phương thức có sẵn, viết `Lớp::phươngThức`. `word -> word.length()` thành `String::length`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Từ lớp vô danh tới lambda

```java
import java.util.ArrayList;
import java.util.List;
import java.util.function.Predicate;

public class Demo {
    static List<String> filter(List<String> words, Predicate<String> keep) {
        List<String> result = new ArrayList<>();
        for (String word : words) {
            if (keep.test(word)) {
                result.add(word);
            }
        }
        return result;
    }

    public static void main(String[] args) {
        List<String> words = List.of("trà", "bánh mì", "sữa", "cà phê");

        System.out.println(filter(words, new Predicate<String>() {
            @Override
            public boolean test(String word) {
                return word.contains(" ");
            }
        }));
        System.out.println(filter(words, word -> word.contains(" ")));
        System.out.println(filter(words, word -> word.length() == 3));
    }
}
```

Kết quả của `Demo.java`:

```
[bánh mì, cà phê]
[bánh mì, cà phê]
[trà, sữa]
```

Hai lần gọi đầu làm cùng một việc. `filter` viết một lần, còn **điều kiện** do nơi gọi quyết định.

### Các interface có sẵn

```java
import java.util.function.BiFunction;
import java.util.function.Consumer;
import java.util.function.Function;
import java.util.function.Predicate;
import java.util.function.Supplier;
import java.util.function.UnaryOperator;

public class BuiltIn {
    public static void main(String[] args) {
        Predicate<Integer> isAdult = age -> age >= 18;
        Function<String, Integer> length = String::length;
        Consumer<String> print = System.out::println;
        Supplier<StringBuilder> newBuilder = StringBuilder::new;
        UnaryOperator<Integer> addTax = price -> price + price / 10;
        BiFunction<Integer, Integer, Integer> multiply = (a, b) -> a * b;

        print.accept(isAdult.test(20) + " " + isAdult.negate().test(20));
        print.accept(length.apply("xin chào") + " " + multiply.apply(6, 7));
        print.accept(newBuilder.get().append("mới").toString());
        print.accept(addTax.andThen(price -> price + " đồng").apply(100));
    }
}
```

Kết quả của `BuiltIn.java`:

```
true false
8 42
mới
110 đồng
```

`negate`, `and`, `or`, `andThen` ghép các hành vi nhỏ thành hành vi lớn hơn.

### Bốn dạng method reference

```java
import java.util.List;
import java.util.function.Function;

public class MethodReferences {
    record Product(String name) {
        static Product parse(String text) {
            return new Product(text.trim());
        }
    }

    static <T, R> List<R> map(List<T> items, Function<T, R> change) {
        return items.stream().map(change).toList();
    }

    public static void main(String[] args) {
        List<Product> products = map(List.of(" trà ", "bánh"), Product::parse);
        System.out.println(map(products, Product::name));
        System.out.println(map(List.of("cam", "ổi"), Product::new));
        String prefix = "Món: ";
        System.out.println(map(List.of("cam", "ổi"), prefix::concat));
    }
}
```

Kết quả của `MethodReferences.java`:

```
[trà, bánh]
[Product[name=cam], Product[name=ổi]]
[Món: cam, Món: ổi]
```

| Dạng | Tương đương |
|---|---|
| `Product::parse` (static) | `text -> Product.parse(text)` |
| `Product::name` (của phần tử) | `product -> product.name()` |
| `Product::new` | `text -> new Product(text)` |
| `prefix::concat` (của đối tượng có sẵn) | `text -> prefix.concat(text)` |

## Cùng làm (We Do): tự viết `map`

```java
static <T, R> List<R> map(List<T> items, ____ change) {
    List<R> result = new ArrayList<>();
    for (T item : items) {
        result.add(change.____(item));
    }
    return result;
}

map(List.of("trà", "bánh"), word -> ____);   // [TRÀ, BÁNH]
map(List.of("trà", "bánh"), ____);           // [3, 4]
```

Gợi ý: hành vi này nhận một thứ và trả về thứ khác. Đó là interface nào trong bảng?

Đáp án (`WeDo.java`):

```java
import java.util.ArrayList;
import java.util.List;
import java.util.function.Function;

public class WeDo {
    static <T, R> List<R> map(List<T> items, Function<T, R> change) {
        List<R> result = new ArrayList<>();
        for (T item : items) {
            result.add(change.apply(item));
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(map(List.of("trà", "bánh"), word -> word.toUpperCase()));
        System.out.println(map(List.of("trà", "bánh"), String::length));
    }
}
```

```
[TRÀ, BÁNH]
[3, 4]
```

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. Tự khai báo functional interface `Discount` nhận giá và trả về giá sau giảm. Thêm `percent(10)` tạo giảm giá theo phần trăm, và `then` để ghép hai giảm giá.
2. `calculate(a, symbol, b)`: thay chuỗi `if` hoặc `switch` bằng một `Map` từ ký hiệu sang phép tính.
3. `orElse(value, fallback)`: chỉ chạy `fallback` khi `value` là `null`. Vì sao nhận `Supplier<T>` thay vì `T`?
4. `all(rules)`: ghép nhiều điều kiện thành một.

```java
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.IntBinaryOperator;
import java.util.function.Predicate;
import java.util.function.Supplier;

public class YouDo {
    @FunctionalInterface
    interface Discount {
        int apply(int price);

        static Discount percent(int percent) {
            return price -> price - price * percent / 100;
        }

        default Discount then(Discount next) {
            return price -> next.apply(apply(price));
        }
    }

    static final Map<String, IntBinaryOperator> OPERATIONS = new LinkedHashMap<>();
    static {
        OPERATIONS.put("+", (a, b) -> a + b);
        OPERATIONS.put("-", (a, b) -> a - b);
        OPERATIONS.put("*", (a, b) -> a * b);
    }

    static int calculate(int a, String symbol, int b) {
        IntBinaryOperator operation = OPERATIONS.get(symbol);
        if (operation == null) {
            throw new IllegalArgumentException("không biết phép " + symbol);
        }
        return operation.applyAsInt(a, b);
    }

    static <T> T orElse(T value, Supplier<T> fallback) {
        return value != null ? value : fallback.get();
    }

    static Predicate<String> all(List<Predicate<String>> rules) {
        return text -> {
            for (Predicate<String> rule : rules) {
                if (!rule.test(text)) {
                    return false;
                }
            }
            return true;
        };
    }

    public static void main(String[] args) {
        System.out.println(Discount.percent(10).then(price -> price - 5000).apply(100_000));
        System.out.println(calculate(6, "*", 7) + " " + calculate(6, "-", 7));
        System.out.println(orElse("có sẵn", () -> {
            throw new IllegalStateException("không được chạy tới đây");
        }));
        Predicate<String> strong = all(List.of(text -> text.length() >= 8, text -> text.chars().anyMatch(Character::isDigit)));
        System.out.println(strong.test("matkhau1") + " " + strong.test("matkhau"));
    }
}
```

```
85000
42 -1
có sẵn
true false
```

`@FunctionalInterface` không bắt buộc, nhưng nó làm trình biên dịch báo lỗi nếu ai đó thêm phương thức trừu tượng thứ hai. Bài 3: truyền `T` thì giá trị dự phòng phải được tính trước, dù có dùng hay không.

# Lỗi hay gặp

1. **Sửa biến bên ngoài trong lambda** (`BrokenCapture.java`):

```
BrokenCapture.java:6: error: local variables referenced from a lambda expression must be final or effectively final
        List.of(1, 2, 3).forEach(n -> total += n);
                                      ^
1 error
error: compilation failed
```

   Lambda chỉ đọc được biến không bao giờ bị gán lại (*effectively final*). Muốn cộng dồn thì dùng vòng lặp, hoặc `stream().mapToInt(...).sum()` ở bài 029. Đừng lách bằng mảng một phần tử.

2. **Lỗi checked trong lambda** (`BrokenChecked.java`):

```
BrokenChecked.java:7: error: unreported exception IOException; must be caught or declared to be thrown
        Function<Path, String> read = path -> Files.readString(path);
                                                              ^
1 error
error: compilation failed
```

   `Function.apply` không khai báo `throws`. Viết một phương thức riêng bắt `IOException` và ném lại `UncheckedIOException`, rồi dùng method reference tới nó.

3. **Tưởng lambda chạy lúc tạo**, và **nhầm `andThen` với `compose`** (`Misconceptions.java`):

```
đã tạo, chưa chạy
  (đang chạy)
chào
andThen 9, compose 7
```

   `andThen` chạy cái đang có trước; `compose` chạy cái truyền vào trước.

4. **Lambda dài hai mươi dòng.** Tách ra thành phương thức có tên rồi dùng method reference. Tên phương thức chính là lời giải thích.

# Tóm tắt

- Lambda là đối tượng của một functional interface, viết gọn.
- `Predicate` hỏi, `Function` biến đổi, `Consumer` tiêu thụ, `Supplier` tạo ra.
- Method reference khi lambda chỉ gọi một phương thức.
- Biến bên ngoài dùng trong lambda không được gán lại.

Bài tiếp theo: `029-streams`, ghép các hành vi nhỏ thành dây chuyền xử lý dữ liệu.
