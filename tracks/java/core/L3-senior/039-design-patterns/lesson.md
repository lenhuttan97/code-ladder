---
title: "Design pattern: Strategy, Factory, Observer và khi nào không cần"
track: java/core
level: L3
prereqs:
  - tracks/java/core/L3-senior/038-solid-principles
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/object-oriented-design-patterns-with-java/
  - https://refactoring.guru/design-patterns/java
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/package-summary.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra vấn đề mà Strategy, Factory, Observer giải quyết.
2. Viết ba pattern đó theo kiểu Java hiện đại, dùng lambda và sealed interface.
3. Đọc được tên pattern trong code người khác và biết nó hứa gì.
4. Chỉ ra vì sao Singleton có trạng thái gây hại cho test.

# Giải thích

**Design pattern** là lời giải đã đặt tên cho một vấn đề lặp lại. Lợi ích lớn nhất là từ vựng chung: nói "đây là một Strategy" thì đồng nghiệp hiểu ngay cấu trúc.

Hãy đi từ **vấn đề** tới pattern, đừng đi ngược lại:

| Vấn đề | Pattern |
|---|---|
| Cùng một việc, nhiều cách làm, chọn lúc chạy | **Strategy** |
| Việc chọn class nào để tạo nằm rải rác khắp nơi | **Factory** |
| Một việc xảy ra, nhiều nơi cần biết | **Observer** |
| Cần làm lại, hoàn tác, xếp hàng các thao tác | **Command** |
| Thêm hành vi quanh một đối tượng mà không sửa nó | **Decorator** |

Từ Java 8, nhiều pattern gọn hẳn. Interface có một phương thức thì viết bằng lambda, không cần mỗi cách một class.

# Ví dụ

## Ví dụ mẫu (I Do)

### Strategy

Phí giao hàng có nhiều cách tính:

```java
import java.util.Map;

public class StrategyDemo {
    interface ShippingFee {
        int of(int grams);
    }

    static final Map<String, ShippingFee> FEES = Map.of(
            "standard", grams -> 15_000 + grams / 1000 * 2_000,
            "express", grams -> 40_000 + grams / 1000 * 5_000,
            "pickup", grams -> 0);

    static int checkout(int total, int grams, ShippingFee fee) {
        return total + fee.of(grams);
    }

    public static void main(String[] args) {
        for (String name : new String[] {"standard", "express", "pickup"}) {
            System.out.println(name + ": " + checkout(100_000, 2_500, FEES.get(name)));
        }
    }
}
```

```
standard: 119000
express: 150000
pickup: 100000
```

`checkout` không biết có bao nhiêu cách. Thêm cách mới là thêm một dòng vào `FEES`. Bạn đã dùng Strategy nhiều lần: `list.sort(comparator)` chính là nó.

### Factory

```java
import java.util.regex.Pattern;

public class FactoryDemo {
    sealed interface Contact permits Email, Phone {
        /** The only place that decides which class fits a text. */
        static Contact parse(String text) {
            String value = text.strip();
            if (value.contains("@")) {
                return new Email(value.toLowerCase());
            }
            if (Pattern.matches("0\\d{9}", value)) {
                return new Phone(value);
            }
            throw new IllegalArgumentException("not a contact: " + text);
        }

        String link();
    }

    record Email(String address) implements Contact {
        public String link() { return "mailto:" + address; }
    }

    record Phone(String number) implements Contact {
        public String link() { return "tel:" + number; }
    }

    public static void main(String[] args) {
        for (String text : new String[] {" Lan@Example.com", "0901234567", "hello"}) {
            try {
                System.out.println(Contact.parse(text).link());
            } catch (IllegalArgumentException error) {
                System.out.println(error.getMessage());
            }
        }
    }
}
```

```
mailto:lan@example.com
tel:0901234567
not a contact: hello
```

- `Contact.parse` là **nơi duy nhất** quyết định dùng class nào. Người gọi chỉ biết `Contact`.
- Tên phương thức nói được ý định, điều mà constructor không làm được.
- `sealed` cho trình biên dịch biết chỉ có hai loại (bài 034).

### Observer

```java
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.function.Consumer;

public class ObserverDemo {
    record OrderPlaced(int orderId, int total) {}

    static class OrderEvents {
        private final List<Consumer<OrderPlaced>> listeners = new CopyOnWriteArrayList<>();

        /** Returns the action that stops listening. */
        Runnable subscribe(Consumer<OrderPlaced> listener) {
            listeners.add(listener);
            return () -> listeners.remove(listener);
        }

        void publish(OrderPlaced event) {
            for (Consumer<OrderPlaced> listener : listeners) {
                try {
                    listener.accept(event);
                } catch (RuntimeException error) {
                    System.out.println("listener failed: " + error.getMessage());
                }
            }
        }
    }

    public static void main(String[] args) {
        OrderEvents events = new OrderEvents();
        Runnable stopMail = events.subscribe(event -> System.out.println("mail for order " + event.orderId()));
        events.subscribe(event -> { throw new IllegalStateException("statistics are down"); });
        events.subscribe(event -> System.out.println("points: " + event.total() / 10));

        events.publish(new OrderPlaced(1, 200));
        stopMail.run();
        events.publish(new OrderPlaced(2, 50));
    }
}
```

```
mail for order 1
listener failed: statistics are down
points: 20
listener failed: statistics are down
points: 5
```

- Nơi đặt hàng không biết có bao nhiêu người nghe.
- Một người nghe bị lỗi không làm người sau mất phần.
- `subscribe` trả về cách hủy. Không hủy thì người nghe bị giữ trong bộ nhớ mãi.
- `CopyOnWriteArrayList` cho phép thêm, bớt người nghe trong lúc đang phát.

## Cùng làm (We Do): lọc sản phẩm

Đừng viết `filterInStock`, `filterCheap`, `filterInStockAndCheap`. Điền chỗ trống:

```java
static List<Product> filter(List<Product> products, ____<Product> rule) {
    ...
    if (rule.____(product)) { result.add(product); }
}

filter(products, inStock.____(cheap));
```

Gợi ý: Java có sẵn interface cho "nhận một thứ, trả đúng hoặc sai", kèm cách ghép hai điều kiện.

Đáp án (`WeDo.java`):

```java
import java.util.ArrayList;
import java.util.List;
import java.util.function.Predicate;

public class WeDo {
    record Product(String name, int price, int stock) {}

    static List<Product> filter(List<Product> products, Predicate<Product> rule) {
        List<Product> result = new ArrayList<>();
        for (Product product : products) {
            if (rule.test(product)) {
                result.add(product);
            }
        }
        return result;
    }

    public static void main(String[] args) {
        List<Product> products = List.of(new Product("pen", 5, 0), new Product("book", 30, 4), new Product("lamp", 90, 2));
        Predicate<Product> inStock = product -> product.stock() > 0;
        Predicate<Product> cheap = product -> product.price() <= 50;
        System.out.println(filter(products, inStock.and(cheap)));
        System.out.println(filter(products, inStock.negate()));
    }
}
```

```
[Product[name=book, price=30, stock=4]]
[Product[name=pen, price=5, stock=0]]
```

Đây cũng là Strategy, với `Predicate` có sẵn. Trước khi tự viết interface, tìm trong `java.util.function`.

## Tự làm (You Do)

1. **Command**: trình soạn thảo có `append` và `undo`. Mỗi thao tác tự biết cách hoàn tác. Hoàn tác khi không còn gì thì sao?
2. **Decorator**: có `Fetcher` hay bị lỗi tạm thời. Viết `Retrying` bọc quanh nó, cùng interface, thử lại tối đa n lần.
3. Tìm một pattern trong thư viện chuẩn: `BufferedReader` bọc `Reader` là gì? `Runnable` đưa vào `Thread` là gì?

Lời giải bài 1 và 2 (`YouDo.java`):

```java
import java.util.ArrayDeque;
import java.util.Deque;

public class YouDo {
    /** Exercise 1: Command. Every change knows how to undo itself. */
    interface Command {
        void run();
        void undo();
    }

    static class Editor {
        private final StringBuilder text = new StringBuilder();
        private final Deque<Command> done = new ArrayDeque<>();

        void append(String addition) {
            execute(new Command() {
                public void run() { text.append(addition); }
                public void undo() { text.setLength(text.length() - addition.length()); }
            });
        }

        void undo() {
            if (!done.isEmpty()) {
                done.pop().undo();
            }
        }

        private void execute(Command command) {
            command.run();
            done.push(command);
        }

        @Override public String toString() { return text.toString(); }
    }

    /** Exercise 2: Decorator. Same interface, extra behaviour around the original. */
    interface Fetcher {
        String fetch(String url);
    }

    record Retrying(Fetcher inner, int attempts) implements Fetcher {
        public String fetch(String url) {
            for (int attempt = 1; ; attempt++) {
                try {
                    return inner.fetch(url);
                } catch (IllegalStateException error) {
                    if (attempt == attempts) {
                        throw error;
                    }
                    System.out.println("attempt " + attempt + " failed");
                }
            }
        }
    }

    public static void main(String[] args) {
        Editor editor = new Editor();
        editor.append("Xin ");
        editor.append("chào");
        editor.undo();
        System.out.println("[" + editor + "]");
        editor.undo();
        editor.undo();
        System.out.println("[" + editor + "]");

        int[] calls = {0};
        Fetcher unstable = url -> {
            if (++calls[0] < 3) {
                throw new IllegalStateException("timeout");
            }
            return "page of " + url;
        };
        System.out.println(new Retrying(unstable, 3).fetch("/home"));
    }
}
```

```
[Xin ]
[]
attempt 1 failed
attempt 2 failed
page of /home
```

Lời giải bài 3: Decorator; Command.

# Lỗi hay gặp

## 1. Singleton có trạng thái thay đổi được

```java
public class MisconceptionSingleton {
    static class Settings {
        static final Settings INSTANCE = new Settings();
        String currency = "VND";
    }

    static String price(int amount) {
        return amount + " " + Settings.INSTANCE.currency;
    }

    static void testExport() {
        Settings.INSTANCE.currency = "USD";
        System.out.println("test 1: " + price(5));
    }

    static void testLocal() {
        System.out.println("test 2: " + price(5) + ", expected 5 VND");
    }

    public static void main(String[] args) {
        testExport();
        testLocal();
    }
}
```

```
test 1: 5 USD
test 2: 5 USD, expected 5 VND
```

Vì sao: hai test dùng chung một object. Chạy riêng thì test 2 xanh, chạy sau test 1 thì đỏ. Đây là biến toàn cục mang tên đẹp.

Sửa: tạo một đối tượng ở `main` và truyền cho nơi cần. Có đúng một bản vì ta chỉ tạo một lần, không phải vì class ép buộc.

## 2. Bọc pattern quanh thứ không thay đổi

`TaxStrategyFactory` cho một mức thuế duy nhất: ba file thay cho một dòng.

Sửa: có trường hợp thứ hai rồi mới tách.

## 3. Đặt tên theo pattern thay vì theo nghiệp vụ

`OrderProcessorStrategyManager` không cho biết nó làm gì.

Sửa: `ShippingFee`, `Contact`. Người đọc nhận ra pattern từ cấu trúc.

# Tóm tắt

- Bắt đầu từ vấn đề, rồi mới tới tên pattern.
- Strategy: nhiều cách làm, thường chỉ cần lambda.
- Factory: gom việc chọn class về một chỗ.
- Observer: báo tin mà không biết ai nghe; nhớ cách hủy đăng ký.
- Tránh Singleton có trạng thái; tạo một lần ở `main` rồi truyền đi.

Bài tiếp theo: `040-layering-and-dto`, chia ứng dụng thành các lớp.
