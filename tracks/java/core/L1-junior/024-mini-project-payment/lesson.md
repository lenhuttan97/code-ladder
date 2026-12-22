---
title: "Mini-project: thanh toán nhiều cách"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/021-interfaces-and-abstract-classes
  - tracks/java/core/L1-junior/022-enums
  - tracks/java/core/L1-junior/023-exceptions
status: verified
scene3d: null
sources:
  - https://dev.java/learn/interfaces/  # dựa vào interface
  - https://dev.java/learn/classes-objects/enums/  # trạng thái bằng enum
  - https://dev.java/learn/exceptions/  # ngoại lệ riêng
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đặt mỗi cách thanh toán vào một lớp sau một interface chung.
- Quản lý trạng thái đơn bằng enum và chặn chuyển trạng thái sai.
- Phân biệt lỗi của người dùng (thẻ hết tiền) với lỗi dùng sai lớp (trả tiền hai lần).
- Thêm một cách trả mới mà không sửa code cũ.

# Giải thích

Bài này khép lại L1, ghép các bài 021–023. Cửa hàng nhận tiền mặt, ví điện tử, mai này có thể thêm thẻ.

## 1. Mỗi công cụ lo một việc

| Nhu cầu | Công cụ |
|---|---|
| Nhiều cách trả, chỗ gọi như nhau | interface `PaymentMethod` |
| Đơn chỉ ở một trong ba trạng thái | enum `OrderStatus` |
| Trả không được, phải có người xử lý | `PaymentException` |

## 2. Trạng thái và đường đi

```
NEW --trả được--> PAID
NEW --trả hỏng--> FAILED --thử lại--> PAID
```

Từ `PAID` không đi đâu nữa. Quy tắc này nằm trong `Order.pay`, không để chỗ gọi tự nhớ.

## 3. Hai loại lỗi

- `PaymentException`: chuyện bình thường khi vận hành, ví không đủ tiền. Chỗ gọi phải bắt và báo khách. Ta cho nó là checked để
  trình biên dịch nhắc.
- `IllegalStateException`: gọi `pay()` trên đơn đã trả. Đây là lỗi của người viết code, không nên bắt rồi lờ đi.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do), bước 1: các cách trả

File `demo/PaymentMethod.java`:

```java
public interface PaymentMethod {
    void charge(long amount) throws PaymentException;

    String name();
}
```

File `demo/PaymentException.java`:

```java
public class PaymentException extends Exception {
    public PaymentException(String message) {
        super(message);
    }
}
```

File `demo/CashPayment.java`:

```java
public class CashPayment implements PaymentMethod {
    @Override
    public void charge(long amount) {
        System.out.println("Thu " + amount + " tiền mặt");
    }

    @Override
    public String name() {
        return "tiền mặt";
    }
}
```

File `demo/WalletPayment.java`:

```java
public class WalletPayment implements PaymentMethod {
    private long balance;

    public WalletPayment(long balance) {
        this.balance = balance;
    }

    @Override
    public void charge(long amount) throws PaymentException {
        if (amount > balance) {
            throw new PaymentException("Ví thiếu " + (amount - balance));
        }
        balance -= amount;
    }

    @Override
    public String name() {
        return "ví điện tử";
    }
}
```

`CashPayment.charge` không ghi `throws`: bản cài đặt được phép hứa ít lỗi hơn interface, không được nhiều hơn.

## Bước 2: đơn hàng

File `demo/OrderStatus.java`:

```java
public enum OrderStatus {
    NEW, FAILED, PAID
}
```

File `demo/Order.java`:

```java
public class Order {
    private final long total;
    private OrderStatus status = OrderStatus.NEW;

    public Order(long total) {
        if (total <= 0) {
            throw new IllegalArgumentException("Tổng tiền phải lớn hơn 0");
        }
        this.total = total;
    }

    public void pay(PaymentMethod method) throws PaymentException {
        if (status == OrderStatus.PAID) {
            throw new IllegalStateException("Đơn đã thanh toán");
        }
        try {
            method.charge(total);
            status = OrderStatus.PAID;
        } catch (PaymentException e) {
            status = OrderStatus.FAILED;
            throw e;
        }
    }

    public OrderStatus getStatus() {
        return status;
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Order order = new Order(50_000);
        PaymentMethod[] attempts = {new WalletPayment(20_000), new CashPayment()};

        for (PaymentMethod method : attempts) {
            try {
                order.pay(method);
                System.out.println("Trả bằng " + method.name() + ": thành công");
            } catch (PaymentException e) {
                System.out.println("Trả bằng " + method.name() + ": " + e.getMessage());
            }
            System.out.println("Trạng thái: " + order.getStatus());
        }
    }
}
```

```text
Trả bằng ví điện tử: Ví thiếu 30000
Trạng thái: FAILED
Thu 50000 tiền mặt
Trả bằng tiền mặt: thành công
Trạng thái: PAID
```

Vì sao viết thế này?

- `Order` chỉ biết `PaymentMethod`; nó không có `if` nào hỏi loại.
- `status = PAID` đứng **sau** `charge`. Đặt trước thì ví hết tiền mà đơn vẫn thành đã trả.
- `catch` rồi `throw e`: đơn ghi lại trạng thái hỏng, sau đó báo tiếp để chỗ gọi nói với khách. Bắt mà không ném lại thì khách tưởng
  đã trả xong.
- Kiểm tra "đã trả chưa" đứng đầu tiên, nên không thể thu tiền hai lần.

## Cùng làm (We Do): thêm thẻ trả sau

Yêu cầu: `CreditPayment` có hạn mức, cho nợ tới hạn mức đó. Không sửa `Order` hay interface.

Điền các chỗ trống. Gợi ý: lớp này cần nhớ điều gì giữa hai lần trả?

```java
public class CreditPayment ____ PaymentMethod {
    private final long limit;
    private long ____;

    public CreditPayment(long limit) {
        this.limit = limit;
    }

    @Override
    public void charge(long amount) ____ PaymentException {
        if (____) {
            throw new PaymentException("Vượt hạn mức " + limit);
        }
        debt += amount;
    }

    @Override
    public String name() {
        return "thẻ trả sau";
    }
}
```

Đáp án, file `weDo/CreditPayment.java`:

```java
public class CreditPayment implements PaymentMethod {
    private final long limit;
    private long debt;

    public CreditPayment(long limit) {
        this.limit = limit;
    }

    @Override
    public void charge(long amount) throws PaymentException {
        if (debt + amount > limit) {
            throw new PaymentException("Vượt hạn mức " + limit);
        }
        debt += amount;
    }

    @Override
    public String name() {
        return "thẻ trả sau";
    }
}
```

File `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        PaymentMethod card = new CreditPayment(100_000);
        for (long total : new long[] {70_000, 40_000}) {
            Order order = new Order(total);
            try {
                order.pay(card);
            } catch (PaymentException e) {
                System.out.println(e.getMessage());
            }
            System.out.println(total + ": " + order.getStatus());
        }
    }
}
```

```text
70000: PAID
Vượt hạn mức 100000
40000: FAILED
```

`Order` không hề thay đổi. Thêm hành vi bằng lớp mới, không sửa lớp cũ.

## Tự làm (You Do)

1. **`youDo1/`** — viết `RecordingPayment` ghi lại mọi số tiền được yêu cầu vào danh sách, dùng để kiểm tra `Order` thu đúng tiền. Tạo
   đơn 50000, trả, in danh sách. Kết quả: `[50000]`.
2. **`youDo2/`** — viết `FallbackPayment(PaymentMethod first, PaymentMethod second)`: thử cách một, hỏng thì dùng cách hai. Nó cũng
   implement `PaymentMethod`. Ví 10000 rồi tiền mặt, đơn 50000. Kết quả: `Thu 50000 tiền mặt`, `PAID`.
3. **`brokenYouDo3/`** — trả một đơn hai lần bằng tiền mặt. Chương trình phải dừng với `Đơn đã thanh toán`.

# Lỗi hay gặp

## 1. Đổi trạng thái trước khi thu tiền

Đoạn này chạy nhưng giao hàng miễn phí, file `wrongStatusFirst/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        BadOrder order = new BadOrder();
        try {
            order.pay(new WalletPayment(0));
        } catch (PaymentException e) {
            System.out.println(e.getMessage());
        }
        System.out.println("Đã trả: " + order.paid);
    }
}

class BadOrder {
    boolean paid;

    void pay(PaymentMethod method) throws PaymentException {
        paid = true;
        method.charge(50_000);
    }
}
```

```text
Ví thiếu 50000
Đã trả: true
```

Vì sao: ngoại lệ dừng phương thức, nhưng dòng trước nó đã chạy rồi. Cách sửa: việc có thể hỏng làm trước, ghi nhận kết quả sau.

## 2. Bản cài đặt ném thêm lỗi checked mới

Sai, file `brokenThrows/Main.java`:

```java
import java.io.IOException;

public class Main {
    public static void main(String[] args) {
        System.out.println(new OnlinePayment());
    }
}

interface Payment {
    void charge(long amount);
}

class OnlinePayment implements Payment {
    @Override
    public void charge(long amount) throws IOException {
        throw new IOException("mất mạng");
    }
}
```

```text
error: charge(long) in OnlinePayment cannot implement charge(long) in Payment
```

Vì sao: chỗ gọi chỉ biết `Payment`, không được báo trước về `IOException`. Cách sửa: bắt `IOException` bên trong rồi ném
`PaymentException`, loại mà interface đã khai báo.

## 3. Chọn cách trả bằng chuỗi `if` trong `Order`

Không báo lỗi, nhưng mỗi cách trả mới lại phải sửa `Order`, và gõ sai `"walet"` thì rơi vào nhánh cuối. Cách sửa: nhận `PaymentMethod`
từ ngoài. Chỗ duy nhất cần biết loại cụ thể là nơi tạo đối tượng.

# Tóm tắt

- Interface cho cách làm, enum cho trạng thái, ngoại lệ cho thất bại.
- Việc có thể hỏng làm trước, đổi trạng thái sau.
- Checked cho chuyện chỗ gọi phải xử lý, `IllegalStateException` cho lỗi lập trình.
- Thêm cách trả mới là thêm một lớp.

Đây là bài cuối L1 của `java/core`. L2 bắt đầu với bài 025.
