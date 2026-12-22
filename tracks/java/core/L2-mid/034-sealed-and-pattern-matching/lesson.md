---
title: "Sealed và pattern matching: xử lý đủ mọi trường hợp"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L1-junior/021-interfaces-and-abstract-classes
  - tracks/java/core/L2-mid/030-records
status: verified
scene3d: null
sources:
  - https://openjdk.org/jeps/409
  - https://openjdk.org/jeps/441
  - https://openjdk.org/jeps/440
  - https://docs.oracle.com/en/java/javase/21/language/pattern-matching.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo một nhóm kiểu đóng bằng `sealed`.
2. Viết `switch` theo kiểu, có điều kiện `when`, và tách record ngay trong `case`.
3. Để trình biên dịch báo khi thiếu một trường hợp.
4. Chọn giữa đa hình (bài 017) và `switch` theo kiểu.

# Giải thích

Bài 021 viết interface mà **ai cũng** cài được. Đôi khi bạn muốn ngược lại: "thanh toán chỉ có thể là tiền mặt, thẻ hoặc chuyển khoản, hết". Bài 022 dùng `enum` cho danh sách cố định, nhưng mọi giá trị enum có cùng các trường. Ở đây mỗi loại mang dữ liệu **khác nhau**:
thẻ có số cuối, chuyển khoản có tên ngân hàng.

- **`sealed`**: interface liệt kê hết những ai được phép cài nó, bằng `permits`. Các kiểu nằm cùng file thì bỏ `permits` cũng được.
- **Pattern matching**: vừa hỏi "có phải kiểu này không?", vừa lấy ra biến có đúng kiểu.

Ghép lại: trình biên dịch biết **đủ** các trường hợp, nên `switch` không cần `default`. Thêm một loại thanh toán mới, mọi `switch` chưa xử lý nó sẽ **không biên dịch được**. Đó là lợi ích lớn nhất.

## Các dạng pattern

| Viết | Khớp khi |
|---|---|
| `case Card card` | là `Card`, đặt tên `card` |
| `case Card card when card.foreign()` | là `Card` **và** điều kiện đúng |
| `case Card(String digits, boolean foreign)` | là `Card`, lấy luôn các thành phần |
| `case null` | là `null` |

Các `case` được thử từ trên xuống, nên trường hợp hẹp phải đứng trước. Mọi thứ trong bài đều là tính năng chính thức của Java 21.

# Ví dụ

## Ví dụ mẫu (I Do)

### Các loại thanh toán

```java
import java.util.List;

public class Demo {
    sealed interface Payment permits Cash, Card, Transfer {}

    record Cash(long received) implements Payment {}

    record Card(String lastDigits, boolean foreign) implements Payment {}

    record Transfer(String bank) implements Payment {}

    static long fee(Payment payment, long amount) {
        return switch (payment) {
            case Cash cash -> 0;
            case Card card when card.foreign() -> amount * 3 / 100;
            case Card card -> amount / 100;
            case Transfer transfer -> 1_000;
        };
    }

    static String describe(Payment payment) {
        return switch (payment) {
            case Cash(long received) -> "tiền mặt, đưa " + received;
            case Card(String digits, boolean foreign) -> "thẻ *" + digits;
            case Transfer(String bank) -> "chuyển khoản " + bank;
        };
    }

    public static void main(String[] args) {
        for (Payment payment : List.of(new Cash(200_000), new Card("4242", true), new Card("1111", false), new Transfer("VCB"))) {
            System.out.println(describe(payment) + ": phí " + fee(payment, 100_000));
        }
    }
}
```

Kết quả của `Demo.java`:

```
tiền mặt, đưa 200000: phí 0
thẻ *4242: phí 3000
thẻ *1111: phí 1000
chuyển khoản VCB: phí 1000
```

`fee` cần cả đối tượng nên đặt tên `card`; `describe` chỉ cần các thành phần nên tách ra luôn.

### `instanceof` không phải ép kiểu nữa

```java
import java.util.List;

public class InstanceOf {
    static String oldStyle(Object value) {
        if (value instanceof String) {
            String text = (String) value;
            return "chuỗi dài " + text.length();
        }
        return "khác";
    }

    static String newStyle(Object value) {
        if (value instanceof String text && !text.isEmpty()) {
            return "chuỗi dài " + text.length();
        }
        return "khác";
    }

    static String kind(Object value) {
        return switch (value) {
            case null -> "không có gì";
            case Integer n when n < 0 -> "số âm";
            case Integer n -> "số " + n;
            case String text -> "chữ " + text;
            case List<?> list -> "danh sách " + list.size() + " phần tử";
            default -> value.getClass().getSimpleName();
        };
    }

    public static void main(String[] args) {
        System.out.println(oldStyle("abc") + " | " + newStyle("abc") + " | " + newStyle(""));
        System.out.println(kind(-3) + " | " + kind(7) + " | " + kind("trà") + " | " + kind(List.of(1, 2)) + " | " + kind(null) + " | " + kind(1.5));
    }
}
```

Kết quả của `InstanceOf.java`:

```
chuỗi dài 3 | chuỗi dài 3 | khác
số âm | số 7 | chữ trà | danh sách 2 phần tử | không có gì | Double
```

`text` dùng được ngay sau `&&`. `kind` nhận `Object`, một kiểu mở, nên **phải** có `default`.

### Cấu trúc lồng nhau

```java
public class Expression {
    sealed interface Expr {}

    record Num(int value) implements Expr {}

    record Add(Expr left, Expr right) implements Expr {}

    record Mul(Expr left, Expr right) implements Expr {}

    static int evaluate(Expr expr) {
        return switch (expr) {
            case Num(int value) -> value;
            case Add(Expr left, Expr right) -> evaluate(left) + evaluate(right);
            case Mul(Expr left, Expr right) -> evaluate(left) * evaluate(right);
        };
    }

    static String show(Expr expr) {
        return switch (expr) {
            case Num(int value) -> String.valueOf(value);
            case Add(Expr left, Num(int zero)) when zero == 0 -> show(left);
            case Add(Expr left, Expr right) -> "(" + show(left) + " + " + show(right) + ")";
            case Mul(Expr left, Expr right) -> show(left) + " * " + show(right);
        };
    }

    public static void main(String[] args) {
        Expr expr = new Mul(new Add(new Num(2), new Num(3)), new Add(new Num(4), new Num(0)));
        System.out.println(show(expr) + " = " + evaluate(expr));
    }
}
```

Kết quả của `Expression.java`:

```
(2 + 3) * 4 = 20
```

Pattern lồng được vào nhau: `Add(Expr left, Num(int zero)) when zero == 0` khớp đúng "cộng với số 0". Trình biên dịch, bộ đọc JSON và công cụ tính thuế đều có hình dạng như thế này.

## Cùng làm (We Do): kết quả hoặc lỗi

```java
____ interface Result<T> {}
record Success<T>(T value) implements Result<T> {}
record Failure<T>(String reason) implements Result<T> {}

static String message(Result<Integer> result) {
    return switch (result) {
        case Success<Integer>(Integer age) ____ age < 18 -> "chưa đủ tuổi";
        case Success<Integer>(Integer age) -> "chào mừng";
        case ____ -> "lỗi: " + reason;
    };
}
```

Gợi ý: có cần `default` không? Đổi chỗ hai `case Success` thì sao?

Đáp án (`WeDo.java`): `sealed`, `when`, `Failure<Integer>(String reason)`. Không cần `default`.

```java
public class WeDo {
    sealed interface Result<T> {}

    record Success<T>(T value) implements Result<T> {}

    record Failure<T>(String reason) implements Result<T> {}

    static Result<Integer> parseAge(String text) {
        if (!text.matches("\\d{1,3}")) {
            return new Failure<>("không phải tuổi: " + text);
        }
        return new Success<>(Integer.parseInt(text));
    }

    static String message(Result<Integer> result) {
        return switch (result) {
            case Success<Integer>(Integer age) when age < 18 -> "chưa đủ tuổi";
            case Success<Integer>(Integer age) -> "chào mừng";
            case Failure<Integer>(String reason) -> "lỗi: " + reason;
        };
    }

    public static void main(String[] args) {
        System.out.println(message(parseAge("20")) + " | " + message(parseAge("15")) + " | " + message(parseAge("abc")));
    }
}
```

```
chào mừng | chưa đủ tuổi | lỗi: không phải tuổi: abc
```

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. Đơn hàng có các sự kiện: tạo (tổng tiền), trả tiền (số tiền), hoàn tiền (số tiền, lý do), hủy. Tính trạng thái cuối cùng từ danh sách sự kiện. Trả tiền cho đơn đã hủy thì báo lỗi.
2. Thêm sự kiện `Shipped(String code)`. Trình biên dịch chỉ ra những chỗ nào phải sửa?

```java
import java.util.List;

public class YouDo {
    sealed interface OrderEvent {}

    record Created(long total) implements OrderEvent {}

    record Paid(long amount) implements OrderEvent {}

    record Refunded(long amount, String reason) implements OrderEvent {}

    record Cancelled() implements OrderEvent {}

    record Balance(long total, long paid, boolean open) {
        Balance after(OrderEvent event) {
            return switch (event) {
                case Created(long newTotal) -> new Balance(newTotal, 0, true);
                case Paid(long amount) when !open -> throw new IllegalStateException("đơn đã hủy");
                case Paid(long amount) -> new Balance(total, paid + amount, true);
                case Refunded(long amount, String reason) -> new Balance(total, paid - amount, open);
                case Cancelled() -> new Balance(total, paid, false);
            };
        }
    }

    static Balance replay(List<OrderEvent> events) {
        Balance balance = new Balance(0, 0, false);
        for (OrderEvent event : events) {
            balance = balance.after(event);
        }
        return balance;
    }

    public static void main(String[] args) {
        System.out.println(replay(List.of(new Created(100), new Paid(60), new Paid(40), new Refunded(10, "vỡ ly"))));
        try {
            replay(List.of(new Created(100), new Cancelled(), new Paid(100)));
        } catch (IllegalStateException error) {
            System.out.println(error.getMessage());
        }
    }
}
```

```
Balance[total=100, paid=90, open=true]
đơn đã hủy
```

## Đa hình hay `switch`?

| Tình huống | Chọn |
|---|---|
| hay thêm **loại** mới, ít thêm thao tác | phương thức trong interface, mỗi loại tự cài |
| các loại cố định, hay thêm **thao tác** mới | `sealed` và `switch` |
| người ngoài cần thêm loại của họ | interface thường, không `sealed` |

# Lỗi hay gặp

1. **Thiếu một trường hợp** (`BrokenMissingCase.java`):

```
BrokenMissingCase.java:11: error: the switch expression does not cover all possible input values
        return switch (shape) {
               ^
1 error
error: compilation failed
```

   Đây là lời nhắc có ích. Hãy xử lý `Triangle`.

2. **Thêm `default` vào `switch` trên kiểu `sealed` để hết lỗi.** Code biên dịch được, nhưng từ đó về sau loại mới sẽ âm thầm rơi vào `default`. Bạn vừa tắt mất lợi ích chính.
3. **Đặt trường hợp rộng lên trước** (`BrokenOrder.java`):

```
BrokenOrder.java:5: error: this case label is dominated by a preceding case label
            case Integer n when n > 100 -> "số lớn";
                 ^
1 error
error: compilation failed
```

   *Dominated* nghĩa là dòng trên đã nuốt hết. Đưa dòng có `when` lên trước.

4. **Quên `null`.** `switch` trên giá trị `null` mà không có `case null` thì ném `NullPointerException`.

# Tóm tắt

- `sealed` khóa danh sách kiểu con.
- `switch` theo kiểu, kèm `when`, tách được cả record.
- Đủ mọi trường hợp thì không cần `default`, và đừng thêm nó.
- Trường hợp hẹp đứng trước.

Bài tiếp theo: `035-junit`, viết test tự động bằng thư viện chuẩn của cộng đồng Java.
