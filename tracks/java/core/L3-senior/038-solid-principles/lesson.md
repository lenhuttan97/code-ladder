---
title: "SOLID: năm câu hỏi khi review một class"
track: java/core
level: L3
prereqs:
  - tracks/java/core/L1-junior/014-encapsulation
  - tracks/java/core/L1-junior/021-interfaces-and-abstract-classes
  - tracks/java/core/L2-mid/026-generics
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/introduction-to-solid-principles/
  - https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nêu năm nguyên lý SOLID, mỗi nguyên lý bằng một câu hỏi review.
2. Tách một class làm quá nhiều việc và truyền phụ thuộc qua constructor.
3. Chỉ ra một class con phá vỡ lời hứa của class cha.
4. Nói khi nào áp dụng SOLID là thừa.

# Giải thích

Code chạy đúng hôm nay có thể rất khó sửa ngày mai. SOLID là năm nguyên lý giúp **thay đổi rẻ hơn**. Dùng chúng như câu hỏi lúc review:

| Chữ | Câu hỏi | Dấu hiệu vi phạm |
|---|---|---|
| **S**ingle responsibility | Có mấy lý do khiến class này phải sửa? | Một class biết cả giá, email và database |
| **O**pen/closed | Thêm một loại mới có phải sửa code cũ không? | Chuỗi `if (type.equals(...))` dài dần |
| **L**iskov substitution | Dùng class con thay class cha, code cũ còn đúng không? | Phương thức ghi đè ném lỗi hoặc đổi hành vi |
| **I**nterface segregation | Có ai bị buộc cài phương thức họ không cần? | `UnsupportedOperationException` |
| **D**ependency inversion | Luật nghiệp vụ có phụ thuộc chi tiết kỹ thuật không? | `new SmtpClient()` nằm trong luật tính giá |

"Một lý do để thay đổi" không có nghĩa là một phương thức. Nó gần với "một nhóm người yêu cầu": kế toán đổi cách tính giá, đội vận hành đổi máy chủ thư.

# Ví dụ

## Ví dụ mẫu (I Do)

### Trước

```java
import java.util.ArrayList;
import java.util.List;

public class Before {
    /** Knows prices, member rules, e-mail and storage. Any of them can force a change here. */
    static class OrderService {
        final List<String> database = new ArrayList<>();

        int place(String product, int price, String memberType) {
            int total = price;
            if (memberType.equals("GOLD")) {
                total = price * 80 / 100;
            } else if (memberType.equals("SILVER")) {
                total = price * 90 / 100;
            }
            database.add(product + ":" + total);
            System.out.println("SMTP connect, send: " + product + " " + total);
            return total;
        }
    }

    public static void main(String[] args) {
        System.out.println(new OrderService().place("book", 100, "GOLD"));
    }
}
```

```
SMTP connect, send: book 80
80
```

Thử hai yêu cầu: thêm hạng BRONZE, và test phép tính giá mà không gửi thư. Cả hai đều phải sửa hoặc né `OrderService`.

### Sau

```java
import java.util.ArrayList;
import java.util.List;

public class After {
    interface Discount {
        int apply(int price);
    }

    interface OrderStore {
        void save(String line);
    }

    interface Notifier {
        void send(String text);
    }

    static class OrderService {
        private final OrderStore store;
        private final Notifier notifier;

        OrderService(OrderStore store, Notifier notifier) {
            this.store = store;
            this.notifier = notifier;
        }

        int place(String product, int price, Discount discount) {
            int total = discount.apply(price);
            store.save(product + ":" + total);
            notifier.send(product + " " + total);
            return total;
        }
    }

    static final Discount GOLD = price -> price * 80 / 100;
    static final Discount NONE = price -> price;

    public static void main(String[] args) {
        List<String> saved = new ArrayList<>();
        List<String> sent = new ArrayList<>();
        OrderService service = new OrderService(saved::add, sent::add);

        System.out.println(service.place("book", 100, GOLD));
        System.out.println(service.place("pen", 10, NONE));

        Discount blackFriday = price -> price / 2;
        System.out.println(service.place("lamp", 60, blackFriday));
        System.out.println(saved + " " + sent.size());
    }
}
```

```
80
10
30
[book:80, pen:10, lamp:30] 3
```

- **S**: `OrderService` chỉ còn điều phối. Lưu trữ và gửi thư nằm ở nơi khác.
- **O**: khuyến mãi `blackFriday` là một giá trị mới, không dòng cũ nào phải sửa.
- **D**: `OrderService` phụ thuộc `OrderStore` và `Notifier`, hai interface do **nó** đặt ra. Trong ví dụ, hai danh sách đóng vai chúng, nên không cần máy chủ thư để chạy thử.

### Liskov: hình vuông không phải hình chữ nhật

```java
import java.util.List;

public class Substitution {
    static class Rectangle {
        protected int width;
        protected int height;

        void setWidth(int width) { this.width = width; }
        void setHeight(int height) { this.height = height; }
        int area() { return width * height; }
    }

    static class Square extends Rectangle {
        @Override void setWidth(int width) { this.width = width; this.height = width; }
        @Override void setHeight(int height) { this.width = height; this.height = height; }
    }

    interface Shape { int area(); }
    record Box(int width, int height) implements Shape { public int area() { return width * height; } }
    record Tile(int side) implements Shape { public int area() { return side * side; } }

    static int stretch(Rectangle rectangle) {
        rectangle.setWidth(5);
        rectangle.setHeight(4);
        return rectangle.area();
    }

    public static void main(String[] args) {
        System.out.println("Rectangle: " + stretch(new Rectangle()) + ", Square: " + stretch(new Square()));
        for (Shape shape : List.of(new Box(5, 4), new Tile(4))) {
            System.out.println(shape + " " + shape.area());
        }
    }
}
```

```
Rectangle: 20, Square: 16
Box[width=5, height=4] 20
Tile[side=4] 16
```

`stretch` đặt rộng 5, cao 4 và chờ diện tích 20. Lời hứa của `Rectangle` là đổi chiều này không đụng chiều kia; `Square` phá lời hứa đó. Trong toán học, hình vuông là hình chữ nhật, nhưng class được đánh giá theo **hành vi**.

Cách sửa: cả hai cùng là `Shape`, không ai kế thừa ai, và không sửa được sau khi tạo.

### Interface nhỏ

```java
public class Segregation {
    interface Machine {
        void print(String text);
        void scan();
    }

    static class OldPrinter implements Machine {
        public void print(String text) { System.out.println("print " + text); }
        public void scan() { throw new UnsupportedOperationException("no scanner"); }
    }

    interface Printer { void print(String text); }
    interface Scanner { String scan(); }

    static class Copier implements Printer, Scanner {
        public void print(String text) { System.out.println("print " + text); }
        public String scan() { return "page"; }
    }

    static void copy(Scanner from, Printer to) {
        to.print(from.scan());
    }

    public static void main(String[] args) {
        try {
            Machine machine = new OldPrinter();
            machine.scan();
        } catch (UnsupportedOperationException error) {
            System.out.println("compiles, then fails: " + error.getMessage());
        }
        Copier copier = new Copier();
        copy(copier, copier);
    }
}
```

```
compiles, then fails: no scanner
print page
```

Với `Machine`, lỗi chỉ lộ khi chạy. Tách ra thì hàm `copy` nói rõ nó cần gì, và máy in cũ không truyền vào được: trình biên dịch chặn.

## Cùng làm (We Do): lời chào theo giờ

Hàm này gọi thẳng `LocalTime.now()`, nên test buổi sáng chỉ xanh vào buổi sáng. Điền chỗ trống để đồng hồ được đưa từ ngoài vào:

```java
static class Greeter {
    private final ____ clock;

    Greeter(____ clock) { this.clock = clock; }

    String greet(String name) {
        boolean morning = LocalTime.now(____).isBefore(LocalTime.NOON);
        return (morning ? "Chào buổi sáng, " : "Xin chào, ") + name;
    }
}
```

Gợi ý: đây là chữ nào trong SOLID? `java.time` có sẵn một class đại diện cho đồng hồ.

Đáp án (`WeDo.java`):

```java
import java.time.Clock;
import java.time.Instant;
import java.time.LocalTime;
import java.time.ZoneOffset;

public class WeDo {
    static class Greeter {
        private final Clock clock;

        Greeter(Clock clock) {
            this.clock = clock;
        }

        String greet(String name) {
            boolean morning = LocalTime.now(clock).isBefore(LocalTime.NOON);
            return (morning ? "Chào buổi sáng, " : "Xin chào, ") + name;
        }
    }

    public static void main(String[] args) {
        Clock eight = Clock.fixed(Instant.parse("2026-12-01T08:00:00Z"), ZoneOffset.UTC);
        Clock fifteen = Clock.fixed(Instant.parse("2026-12-01T15:00:00Z"), ZoneOffset.UTC);
        System.out.println(new Greeter(eight).greet("Lan"));
        System.out.println(new Greeter(fifteen).greet("Lan"));
    }
}
```

```
Chào buổi sáng, Lan
Xin chào, Lan
```

## Tự làm (You Do)

1. Hàm xuất báo cáo có `if (format.equals("csv")) ... else if ...`. Thiết kế lại để thêm định dạng mà không sửa hàm.
2. Đưa danh sách định dạng từ ngoài vào, và báo lỗi rõ khi tên không tồn tại.
3. Mở một class dài nhất trong project của bạn. Ghi ra các "lý do phải sửa" của nó. Có mấy cái?

Lời giải bài 1 và 2 (`YouDo.java`):

```java
import java.util.List;
import java.util.Map;
import java.util.StringJoiner;

public class YouDo {
    record Sale(String product, int amount) {}

    /** Exercise 1: one way to write a report, open for new formats. */
    interface ReportFormat {
        String write(List<Sale> sales);
    }

    static class CsvFormat implements ReportFormat {
        public String write(List<Sale> sales) {
            StringJoiner lines = new StringJoiner("\n");
            sales.forEach(sale -> lines.add(sale.product() + "," + sale.amount()));
            return lines.toString();
        }
    }

    static class TextFormat implements ReportFormat {
        public String write(List<Sale> sales) {
            int total = sales.stream().mapToInt(Sale::amount).sum();
            return sales.size() + " sales, total " + total;
        }
    }

    /** Exercise 2: the formats come from outside; an unknown name is reported at once. */
    static class ReportService {
        private final Map<String, ReportFormat> formats;

        ReportService(Map<String, ReportFormat> formats) {
            this.formats = Map.copyOf(formats);
        }

        String create(String format, List<Sale> sales) {
            ReportFormat writer = formats.get(format);
            if (writer == null) {
                throw new IllegalArgumentException("unknown format: " + format);
            }
            return writer.write(sales);
        }
    }

    public static void main(String[] args) {
        List<Sale> sales = List.of(new Sale("pen", 5), new Sale("book", 30));
        ReportService service = new ReportService(Map.of("csv", new CsvFormat(), "text", new TextFormat()));
        System.out.println(service.create("csv", sales));
        System.out.println(service.create("text", sales));
        try {
            service.create("pdf", sales);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
    }
}
```

```
pen,5
book,30
2 sales, total 35
unknown format: pdf
```

# Lỗi hay gặp

## 1. Mỗi class một interface, dù chỉ có một cách cài đặt

`UserNameFormatter` và `UserNameFormatterImpl`, chỉ có một bản và không ai định có bản thứ hai. Người đọc phải nhảy thêm một file mà không được gì.

Sửa: thêm interface tại **ranh giới** (database, mạng, đồng hồ) hoặc khi có bản cài đặt thứ hai. Một số nhóm quy ước luôn có interface; theo quy ước đó cũng được, miễn là thống nhất.

## 2. Hiểu S thành "class thật nhỏ"

Tách `OrderValidator`, `OrderSaver`, `OrderMailer`, mỗi class một phương thức, mà lần nào sửa cũng phải sửa cả ba thì chúng vốn là một.

Sửa: thứ thay đổi cùng nhau thì ở cùng nhau.

## 3. Dự đoán trước mọi thay đổi

Xây khung cho mười loại thanh toán khi mới có một loại. Loại thứ hai xuất hiện thường khác hẳn dự đoán.

Sửa: viết đơn giản, chờ loại thứ hai thật sự tới rồi tách.

# Tóm tắt

- SOLID là câu hỏi review, mục đích là thay đổi rẻ hơn.
- Thứ thay đổi vì lý do khác nhau thì tách ra; cùng lý do thì để chung.
- Class con phải giữ lời hứa của class cha, không chỉ cùng kiểu.
- Truyền phụ thuộc qua constructor để thay được khi test.
- Đừng trừu tượng hóa cho thứ chưa tồn tại.

Bài tiếp theo: `039-design-patterns`, vài cách ghép class đã có tên gọi chung.
