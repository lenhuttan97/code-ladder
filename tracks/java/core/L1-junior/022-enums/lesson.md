---
title: "Enum: tập giá trị cố định"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L0-beginner/007-conditionals
  - tracks/java/core/L1-junior/012-classes-and-objects
status: verified
scene3d: null
sources:
  - https://dev.java/learn/classes-objects/enums/  # enum có trường và phương thức
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Enum.html  # values, valueOf, name, ordinal
  - https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.28  # switch expression phải đủ trường hợp
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Thay chuỗi hay số rời rạc bằng `enum`.
- Dùng `enum` trong `switch` và để trình biên dịch báo khi thiếu trường hợp.
- Thêm trường và phương thức cho từng giá trị.
- Đổi giữa chuỗi và `enum`, xử lý chuỗi không hợp lệ.

# Giải thích

Đơn hàng có trạng thái: mới, đã trả tiền, đã giao, đã hủy. Lưu bằng chuỗi thì `"paid"`, `"Paid"`, `"payed"` đều biên dịch được, và
lỗi chính tả chỉ lộ ra khi đơn bị kẹt. **Enum** là kiểu chỉ có đúng những giá trị bạn liệt kê.

## 1. Khai báo và so sánh

```java
enum OrderStatus { NEW, PAID, SHIPPED, CANCELLED }
```

Tên giá trị viết hoa. Dùng: `OrderStatus status = OrderStatus.PAID;`. Gõ `OrderStatus.PAYED` là lỗi biên dịch ngay.

Mỗi giá trị chỉ có một đối tượng duy nhất, nên so bằng `==` là đúng và an toàn cả khi biến là `null`.

## 2. `switch` với enum

Trong `switch`, chỉ cần ghi `PAID`, không cần `OrderStatus.PAID`. Khi `switch` **trả về giá trị**, Java bắt buộc xử lý đủ mọi
trường hợp. Đừng thêm `default` nếu đã liệt kê hết: nhờ vậy, sau này thêm giá trị mới, trình biên dịch chỉ ra mọi chỗ cần sửa.

## 3. Trường và phương thức

Enum là một lớp đặc biệt: mỗi giá trị có thể mang dữ liệu qua constructor. Kích cỡ `SMALL` có phụ phí 0, `LARGE` có phụ phí 10000.
Dữ liệu nằm cạnh tên, không phải viết `switch` để tra.

## 4. Các phương thức có sẵn

| Lệnh | Trả về |
|---|---|
| `OrderStatus.values()` | mảng mọi giá trị, đúng thứ tự khai báo |
| `status.name()` | `"PAID"` |
| `OrderStatus.valueOf("PAID")` | giá trị tương ứng; sai tên thì `IllegalArgumentException` |

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/Size.java`:

```java
public enum Size {
    SMALL("nhỏ", 0),
    MEDIUM("vừa", 5_000),
    LARGE("lớn", 10_000);

    private final String label;
    private final int extraPrice;

    Size(String label, int extraPrice) {
        this.label = label;
        this.extraPrice = extraPrice;
    }

    public String getLabel() {
        return label;
    }

    public int priceFrom(int basePrice) {
        return basePrice + extraPrice;
    }
}
```

File `demo/OrderStatus.java`:

```java
public enum OrderStatus {
    NEW, PAID, SHIPPED, CANCELLED;

    public boolean canCancel() {
        return switch (this) {
            case NEW, PAID -> true;
            case SHIPPED, CANCELLED -> false;
        };
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        for (Size size : Size.values()) {
            System.out.println("Trà " + size.getLabel() + ": " + size.priceFrom(20_000));
        }

        OrderStatus status = OrderStatus.PAID;
        System.out.println(status + " hủy được: " + status.canCancel());
        System.out.println("SHIPPED hủy được: " + OrderStatus.valueOf("SHIPPED").canCancel());
    }
}
```

```text
Trà nhỏ: 20000
Trà vừa: 25000
Trà lớn: 30000
PAID hủy được: true
SHIPPED hủy được: false
```

Vì sao viết thế này?

- Danh sách giá trị kết thúc bằng `;` khi phía sau còn trường hay phương thức.
- Constructor của enum không ghi `public`: chỉ Java được gọi, một lần cho mỗi giá trị.
- `canCancel` nằm trong enum, nên quy tắc "đã giao thì không hủy được" chỉ có một chỗ.
- `switch` không có `default`. Thêm trạng thái `RETURNED` là chỗ này báo lỗi biên dịch, nhắc bạn quyết định.

## Cùng làm (We Do): đèn giao thông

Yêu cầu: `TrafficLight` có ba giá trị kèm số giây; `next()` trả về đèn kế tiếp: xanh → vàng → đỏ → xanh.

Điền các chỗ trống. Gợi ý: trong enum, `this` là giá trị đang được hỏi.

```java
public enum TrafficLight {
    GREEN(30), YELLOW(3), RED(25)____

    private final int seconds;

    ____(int seconds) {
        this.seconds = seconds;
    }

    public TrafficLight next() {
        return switch (____) {
            case GREEN -> YELLOW;
            case YELLOW -> ____;
            case RED -> GREEN;
        };
    }

    public int getSeconds() {
        return seconds;
    }
}
```

Đáp án, file `weDo/TrafficLight.java`:

```java
public enum TrafficLight {
    GREEN(30), YELLOW(3), RED(25);

    private final int seconds;

    TrafficLight(int seconds) {
        this.seconds = seconds;
    }

    public TrafficLight next() {
        return switch (this) {
            case GREEN -> YELLOW;
            case YELLOW -> RED;
            case RED -> GREEN;
        };
    }

    public int getSeconds() {
        return seconds;
    }
}
```

File `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        TrafficLight light = TrafficLight.GREEN;
        int total = 0;
        for (int i = 0; i < 3; i++) {
            System.out.println(light + " " + light.getSeconds() + " giây");
            total += light.getSeconds();
            light = light.next();
        }
        System.out.println("Một vòng: " + total + " giây, quay về " + light);
    }
}
```

```text
GREEN 30 giây
YELLOW 3 giây
RED 25 giây
Một vòng: 58 giây, quay về GREEN
```

## Tự làm (You Do)

1. **`youDo1/`** — enum `Weekday` đủ 7 ngày, có `isWeekend()`. Đếm số ngày nghỉ bằng `values()`. Kết quả: `2`.
2. **`youDo2/`** — enum `Level` với `MIN_SCORE` từng bậc: `EXCELLENT(8)`, `GOOD(6.5)`, `AVERAGE(5)`, `WEAK(0)`. Viết
   `static Level of(double score)` duyệt `values()` và trả về bậc đầu tiên đạt. Thử 9, 6.5, 3. Kết quả: `EXCELLENT`, `GOOD`,
   `WEAK`.
3. **`youDo3/`** — đếm đơn theo trạng thái bằng `Map<OrderStatus, Integer>`; dùng `EnumMap` (`new EnumMap<>(OrderStatus.class)`) để in
   theo thứ tự khai báo. Các đơn: PAID, NEW, PAID. Kết quả: `{NEW=1, PAID=2}`.

# Lỗi hay gặp

## 1. Quên một trường hợp trong `switch`

Sai, file `brokenSwitch/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(label(Status.NEW));
    }

    static String label(Status status) {
        return switch (status) {
            case NEW -> "mới";
            case PAID -> "đã trả";
        };
    }
}

enum Status {
    NEW, PAID, CANCELLED
}
```

```text
error: the switch expression does not cover all possible input values
```

Vì sao: thiếu `CANCELLED`. Đây là lỗi có ích. Cách sửa: thêm trường hợp, đừng vá bằng `default -> ""`.

## 2. `valueOf` với chuỗi không đúng tên

Sai, file `brokenValueOf/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(Status.valueOf("paid"));
    }
}

enum Status {
    NEW, PAID
}
```

```text
java.lang.IllegalArgumentException: No enum constant Status.paid
```

Vì sao: `valueOf` phân biệt hoa thường. Cách sửa: `Status.valueOf(text.trim().toUpperCase())`, và bắt ngoại lệ (bài 023) vì người
dùng vẫn có thể gõ sai.

## 3. Lưu `ordinal()`

Đoạn này chạy nhưng hỏng về sau, file `wrongOrdinal/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        int saved = OldStatus.PAID.ordinal();
        System.out.println(NewStatus.values()[saved]);
    }
}

enum OldStatus {
    NEW, PAID
}

enum NewStatus {
    NEW, WAITING, PAID
}
```

```text
WAITING
```

Vì sao: `ordinal()` là số thứ tự khai báo; chèn một giá trị vào giữa là mọi số đã lưu bị lệch. Ở đây đơn đã trả biến thành đang
chờ. Cách sửa: lưu `name()`, đọc lại bằng `valueOf`.

# Tóm tắt

- `enum` giới hạn giá trị, gõ sai là lỗi biên dịch; so bằng `==`.
- `switch` trả về giá trị phải đủ trường hợp; bỏ `default` để được nhắc khi thêm giá trị.
- Enum mang được trường, constructor, phương thức.
- `valueOf` báo lỗi với tên lạ; lưu `name()`, không lưu `ordinal()`.

Bài tiếp theo: `023-exceptions` — báo và xử lý lỗi lúc chạy.
