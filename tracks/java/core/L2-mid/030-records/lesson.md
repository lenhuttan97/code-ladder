---
title: "Record: lớp dữ liệu trong một dòng"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L1-junior/012-classes-and-objects
  - tracks/java/core/L2-mid/026-generics
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/
  - https://openjdk.org/jeps/395
  - https://docs.oracle.com/en/java/javase/21/language/records.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Thay một lớp chỉ chứa dữ liệu bằng `record`, và nói rõ record tự có những gì.
2. Kiểm tra và chuẩn hóa dữ liệu trong constructor rút gọn.
3. "Sửa" một record bằng cách tạo bản mới.
4. Nhận ra khi nào record **chưa** thật sự bất biến, và khi nào không nên dùng record.

# Giải thích

Các bài trước đã dùng `record` như một lối tắt. Giờ ta xem nó là gì.

Lớp dữ liệu viết tay cần: trường `private final`, constructor, phương thức đọc, `equals`, `hashCode`, `toString`. Hơn 30 dòng, và thêm một trường là phải sửa bốn chỗ. Quên `hashCode` thì `HashMap` hỏng (bài 019).

```java
record Product(String name, int price) {}
```

Một dòng này có đủ tất cả. Phần trong ngoặc gọi là các **thành phần** (component). Record:

- **bất biến**: các trường là `final`, không có setter;
- so sánh **theo giá trị**: hai record cùng nội dung là bằng nhau;
- là lớp `final`, không kế thừa lớp khác và không bị kế thừa; vẫn `implements` interface được;
- phương thức đọc tên là `name()`, không phải `getName()`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Viết tay và record

```java
import java.util.Objects;
import java.util.Set;

public class Demo {
    static final class ProductClass {
        private final String name;
        private final int price;

        ProductClass(String name, int price) {
            this.name = name;
            this.price = price;
        }

        String name() {
            return name;
        }

        int price() {
            return price;
        }

        @Override
        public boolean equals(Object other) {
            return other instanceof ProductClass that && price == that.price && Objects.equals(name, that.name);
        }

        @Override
        public int hashCode() {
            return Objects.hash(name, price);
        }

        @Override
        public String toString() {
            return "ProductClass[name=" + name + ", price=" + price + "]";
        }
    }

    record Product(String name, int price) {}

    public static void main(String[] args) {
        System.out.println(new ProductClass("trà", 30));
        Product tea = new Product("trà", 30);
        System.out.println(tea + " " + tea.name() + " " + tea.price());
        System.out.println("bằng nhau: " + tea.equals(new Product("trà", 30)));
        System.out.println("tìm được trong Set: " + Set.of(tea).contains(new Product("trà", 30)));
    }
}
```

Kết quả của `Demo.java`:

```
ProductClass[name=trà, price=30]
Product[name=trà, price=30] trà 30
bằng nhau: true
tìm được trong Set: true
```

### Kiểm tra dữ liệu, và tạo bản mới

```java
public class Compact {
    record Money(long amount, String currency) {
        Money {
            if (amount < 0) {
                throw new IllegalArgumentException("số tiền âm: " + amount);
            }
            currency = currency.toUpperCase();
        }

        static Money dong(long amount) {
            return new Money(amount, "VND");
        }

        Money plus(Money other) {
            if (!currency.equals(other.currency)) {
                throw new IllegalArgumentException("khác loại tiền: " + currency + " và " + other.currency);
            }
            return new Money(amount + other.amount, currency);
        }

        Money withAmount(long newAmount) {
            return new Money(newAmount, currency);
        }
    }

    public static void main(String[] args) {
        Money price = Money.dong(30_000);
        System.out.println(price.plus(new Money(5_000, "vnd")));
        System.out.println(price.withAmount(1) + " bản gốc " + price);
        for (Runnable action : new Runnable[] {() -> new Money(-1, "VND"), () -> price.plus(new Money(1, "USD"))}) {
            try {
                action.run();
            } catch (IllegalArgumentException error) {
                System.out.println(error.getMessage());
            }
        }
    }
}
```

Kết quả của `Compact.java`:

```
Money[amount=35000, currency=VND]
Money[amount=1, currency=VND] bản gốc Money[amount=30000, currency=VND]
số tiền âm: -1
khác loại tiền: VND và USD
```

- `Money { ... }` không có ngoặc tham số: đó là **constructor rút gọn**. Nó chạy trước khi các trường được gán, nên bạn có thể kiểm tra và sửa lại giá trị của tham số.
- Nhờ chuẩn hóa, `"vnd"` và `"VND"` là cùng một loại tiền.
- `plus` và `withAmount` trả về đối tượng **mới**; `price` không đổi.
- `Money.dong(30_000)` là phương thức tạo có tên, đọc rõ hơn `new Money(30_000, "VND")`.

### Khóa ghép cho Map

```java
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

public class MapKey {
    record Sale(String shop, int month, int total) {}

    public static void main(String[] args) {
        List<Sale> sales = List.of(new Sale("Huế", 1, 100), new Sale("Huế", 1, 50), new Sale("Huế", 2, 70));

        record ShopMonth(String shop, int month) {}
        Map<ShopMonth, Integer> totals = sales.stream().collect(Collectors.groupingBy(
                sale -> new ShopMonth(sale.shop(), sale.month()), Collectors.summingInt(Sale::total)));

        System.out.println(totals.get(new ShopMonth("Huế", 1)) + " " + totals.get(new ShopMonth("Huế", 2)));
    }
}
```

Kết quả của `MapKey.java`:

```
150 70
```

Record khai báo được **ngay trong phương thức**, rất hợp cho kết quả trung gian của stream.

## Cùng làm (We Do): khoảng ngày

```java
record DateRange(int from, int to) {
    ____ {
        if (____) {
            throw new IllegalArgumentException(from + " đứng sau " + to);
        }
    }

    int days() {
        return ____;
    }

    boolean overlaps(DateRange other) {
        return ____ && ____;
    }
}
```

Gợi ý: từ ngày 3 tới ngày 7 là mấy ngày, tính cả hai đầu? Hai khoảng chồng nhau khi mỗi khoảng bắt đầu không muộn hơn lúc khoảng kia kết thúc.

Đáp án (`WeDo.java`):

```java
public class WeDo {
    record DateRange(int from, int to) {
        DateRange {
            if (from > to) {
                throw new IllegalArgumentException(from + " đứng sau " + to);
            }
        }

        int days() {
            return to - from + 1;
        }

        boolean overlaps(DateRange other) {
            return from <= other.to && other.from <= to;
        }
    }

    public static void main(String[] args) {
        DateRange trip = new DateRange(3, 7);
        System.out.println(trip.days() + " " + trip.overlaps(new DateRange(7, 9)) + " " + trip.overlaps(new DateRange(8, 9)));
    }
}
```

```
5 true false
```

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `Email(value)`: bỏ khoảng trắng, đổi sang chữ thường, từ chối chuỗi không giống email.
2. `Order(customer, items)`: danh sách bên trong không ai sửa được; `add(item)` trả về đơn mới.
3. `Circle` và `Square` cùng cài interface `Shape`.

```java
import java.util.ArrayList;
import java.util.List;

public class YouDo {
    record Email(String value) {
        Email {
            value = value.strip().toLowerCase();
            if (!value.matches("[^@\\s]+@[^@\\s]+\\.[^@\\s]+")) {
                throw new IllegalArgumentException("email không hợp lệ: " + value);
            }
        }
    }

    record Order(String customer, List<String> items) {
        Order {
            items = List.copyOf(items);
        }

        Order add(String item) {
            List<String> more = new ArrayList<>(items);
            more.add(item);
            return new Order(customer, more);
        }
    }

    interface Shape {
        double area();
    }

    record Circle(double radius) implements Shape {
        public double area() {
            return Math.PI * radius * radius;
        }
    }

    record Square(double side) implements Shape {
        public double area() {
            return side * side;
        }
    }

    public static void main(String[] args) {
        System.out.println(new Email("  Lan@Example.com ").equals(new Email("lan@example.com")));
        List<String> source = new ArrayList<>(List.of("trà"));
        Order order = new Order("Lan", source);
        source.add("chen ngang");
        System.out.println(order + " -> " + order.add("bánh").items());
        for (Shape shape : List.of(new Circle(1), new Square(2))) {
            System.out.printf("%.2f%n", shape.area());
        }
    }
}
```

```
true
Order[customer=Lan, items=[trà]] -> [trà, bánh]
3.14
4.00
```

Bài 1: khi một phương thức nhận `Email` thay vì `String`, nó biết chắc dữ liệu đã được kiểm tra.

## Khi nào không dùng record?

- Đối tượng có trạng thái thay đổi (giỏ hàng đang mở, kết nối mạng).
- Cần giấu cách lưu dữ liệu bên trong: record công khai mọi thành phần.
- Cần kế thừa từ một lớp khác.

# Lỗi hay gặp

1. **Gán lại trường** (`BrokenSetter.java`):

```
BrokenSetter.java:4: error: cannot assign a value to final variable price
            price = price - 1;
            ^
1 error
error: compilation failed
```

   Viết phương thức trả về record mới.

2. **Tưởng record tự làm bất biến cả nội dung bên trong**, và **dùng mảng làm thành phần** (`Misconceptions.java`):

```java
import java.util.ArrayList;
import java.util.List;

public class Misconceptions {
    record Cart(List<String> items) {}

    record Scores(int[] values) {}

    public static void main(String[] args) {
        List<String> items = new ArrayList<>(List.of("trà"));
        Cart cart = new Cart(items);
        items.add("bánh");
        cart.items().add("sữa");
        System.out.println("bất biến nửa vời: " + cart);

        System.out.println("mảng so theo địa chỉ: " + new Scores(new int[] {1}).equals(new Scores(new int[] {1})));
    }
}
```

```
bất biến nửa vời: Cart[items=[trà, bánh, sữa]]
mảng so theo địa chỉ: false
```

   Trường `items` không trỏ sang danh sách khác được, nhưng danh sách đó vẫn sửa được, từ hai phía. Dùng `List.copyOf` trong constructor. Mảng so theo địa chỉ, nên thay bằng `List`.

3. **Gọi `getName()`.** Record dùng `name()`.

# Tóm tắt

- Record: dữ liệu bất biến, so theo giá trị, có sẵn `equals`, `hashCode`, `toString`.
- Constructor rút gọn để kiểm tra và chuẩn hóa.
- Muốn đổi thì tạo bản mới.
- Danh sách bên trong cần `List.copyOf`.

Bài tiếp theo: `031-mini-project-data-processor`, ghép collection, generics, lambda, stream và record.
