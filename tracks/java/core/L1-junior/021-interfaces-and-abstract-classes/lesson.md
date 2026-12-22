---
title: "Interface và abstract class"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/017-polymorphism
  - tracks/java/core/L1-junior/018-arraylist
status: verified
scene3d: null
sources:
  - https://dev.java/learn/interfaces/  # interface, default method
  - https://dev.java/learn/inheritance/abstract-classes/  # abstract class, khi nào chọn
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Khai báo interface và viết lớp `implements` nó.
- Viết code chỉ dựa vào interface để đổi cách làm mà không sửa chỗ gọi.
- Đọc được `default` method.
- Chọn giữa interface và abstract class, nêu lý do.

# Giải thích

Bài 017 dùng lớp cha `Delivery` cho mọi cách giao hàng. Lớp cha đó phải có sẵn một bản `fee` dù có khi chẳng có công thức nào là
"mặc định". Và một lớp chỉ có một lớp cha. Hai công cụ dưới đây giải quyết hai chuyện này.

## 1. Interface: danh sách việc phải làm được

```java
interface Notifier {
    void send(String message);
}
```

**Interface** chỉ nói "ai là `Notifier` thì phải có `send`", không nói làm thế nào. Lớp ghi `implements Notifier` thì phải viết
đủ, thiếu là lỗi biên dịch. Phương thức trong interface mặc định là `public`, nên bản cài đặt cũng phải ghi `public`.

Một lớp implement được **nhiều** interface: `class Phone implements Camera, MusicPlayer`.

## 2. Dựa vào interface

Biến, tham số kiểu interface nhận mọi lớp implement nó. `OrderService` nhận một `Notifier`, không cần biết đó là email hay SMS.
Đổi cách gửi thì đưa vào đối tượng khác. Khi kiểm thử, đưa vào một bản giả chỉ ghi lại tin nhắn.

`List` ở bài 018 chính là interface, `ArrayList` là một cách cài đặt.

## 3. `default` method

Interface được có phương thức viết sẵn, bắt đầu bằng `default`. Lớp nào không viết lại thì dùng bản đó. Thường gặp khi thư viện
muốn thêm phương thức mới mà không làm hỏng các lớp cũ; `List.sort` là một ví dụ.

## 4. Abstract class: lớp cha chưa hoàn chỉnh

`abstract class` có trường, constructor, phương thức viết sẵn, và một số phương thức `abstract` chỉ có tên, để lớp con viết.
Không `new` trực tiếp được.

| | Interface | Abstract class |
|---|---|---|
| Trường riêng cho từng đối tượng | không | có |
| Constructor | không | có |
| Một lớp dùng được mấy cái | nhiều | một |
| Diễn tả | "làm được việc X" | "là một loại Y, có phần chung" |

Bắt đầu bằng interface. Chỉ dùng abstract class khi các lớp con thật sự có chung **dữ liệu** hay các bước xử lý.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/Notifier.java`:

```java
public interface Notifier {
    void send(String message);

    default void sendAll(String[] messages) {
        for (String message : messages) {
            send(message);
        }
    }
}
```

File `demo/EmailNotifier.java`:

```java
public class EmailNotifier implements Notifier {
    private final String address;

    public EmailNotifier(String address) {
        this.address = address;
    }

    @Override
    public void send(String message) {
        System.out.println("[email " + address + "] " + message);
    }
}
```

File `demo/RecordingNotifier.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class RecordingNotifier implements Notifier {
    private final List<String> sent = new ArrayList<>();

    @Override
    public void send(String message) {
        sent.add(message);
    }

    public List<String> getSent() {
        return List.copyOf(sent);
    }
}
```

File `demo/OrderService.java`:

```java
public class OrderService {
    private final Notifier notifier;

    public OrderService(Notifier notifier) {
        this.notifier = notifier;
    }

    public void place(String product) {
        notifier.send("Đã đặt " + product);
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Notifier email = new EmailNotifier("lan@example.com");
        new OrderService(email).place("sách Java");
        email.sendAll(new String[] {"Đang đóng gói", "Đang giao"});

        RecordingNotifier recorder = new RecordingNotifier();
        new OrderService(recorder).place("bút");
        System.out.println("Ghi lại: " + recorder.getSent());
    }
}
```

```text
[email lan@example.com] Đã đặt sách Java
[email lan@example.com] Đang đóng gói
[email lan@example.com] Đang giao
Ghi lại: [Đã đặt bút]
```

Vì sao viết thế này?

- `OrderService` chỉ biết `Notifier`. Đổi từ email sang ghi lại không sửa một chữ nào trong nó.
- `notifier` được đưa vào qua constructor. Nếu `OrderService` tự viết `new EmailNotifier(...)` bên trong thì không đổi được nữa.
- `sendAll` là `default`, chỉ dựa vào `send`, nên mọi lớp có sẵn.
- `RecordingNotifier` cho phép kiểm tra "đặt hàng có gửi tin không" mà không gửi email thật.

## Cùng làm (We Do): abstract class cho báo cáo

Yêu cầu: mọi báo cáo in theo thứ tự tiêu đề → nội dung → chữ ký. Tiêu đề và chữ ký giống nhau; nội dung mỗi loại một khác.

Điền các chỗ trống. Gợi ý: phần nào lớp cha **không thể** viết thay lớp con?

```java
____ class Report {
    private final String title;

    Report(String title) {
        this.title = title;
    }

    ____ String body();

    String render() {
        return "== " + title + " ==\n" + ____ + "\n-- Hết --";
    }
}

class SalesReport ____ Report {
    private final int total;

    SalesReport(int total) {
        ____;
        this.total = total;
    }

    @Override
    String body() {
        return "Doanh thu: " + total;
    }
}
```

Đáp án, file `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Report report = new SalesReport(180_000);
        System.out.println(report.render());
    }
}

abstract class Report {
    private final String title;

    Report(String title) {
        this.title = title;
    }

    abstract String body();

    String render() {
        return "== " + title + " ==\n" + body() + "\n-- Hết --";
    }
}

class SalesReport extends Report {
    private final int total;

    SalesReport(int total) {
        super("Bán hàng");
        this.total = total;
    }

    @Override
    String body() {
        return "Doanh thu: " + total;
    }
}
```

```text
== Bán hàng ==
Doanh thu: 180000
-- Hết --
```

Ở đây abstract class hợp lý vì có trường chung (`title`) và trình tự chung (`render`).

## Tự làm (You Do)

1. **`youDo1/`** — interface `Shape` có `double area()`; lớp `Square` và `Rectangle`. Tính tổng diện tích một `List<Shape>` gồm
   vuông cạnh 3 và chữ nhật 2×5. Kết quả: `19.0`.
2. **`youDo2/`** — interface `Discount` có `long apply(long price)`. Viết `PercentDiscount`, `FixedDiscount` (không xuống dưới 0) và
   `NoDiscount`. Áp dụng 10%, giảm 30000, không giảm cho giá 20000. Kết quả: `18000`, `0`, `20000`.
3. **`youDo3/`** — một lớp `SmartWatch` implement cả `Clock` (`String time()`) và `StepCounter` (`int steps()`). Viết hai hàm, mỗi
   hàm chỉ nhận một interface. Kết quả: `08:30`, `4200`.
4. Với mỗi tình huống, chọn interface hay abstract class: (a) các cách sắp xếp khác nhau; (b) các loại nhân viên đều có tên, mã, ngày
   vào làm; (c) những thứ in được ra PDF. So với gợi ý ở câu 7 của quiz.

# Lỗi hay gặp

## 1. Thiếu phương thức của interface

Sai, file `brokenMissing/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        new SmsNotifier();
    }
}

interface Notifier {
    void send(String message);
}

class SmsNotifier implements Notifier {
    void send(String phone, String message) {
        System.out.println(phone + message);
    }
}
```

```text
error: SmsNotifier is not abstract and does not override abstract method send(String) in Notifier
```

Vì sao: `send` có hai tham số là phương thức khác. Cách sửa: viết đúng `send(String message)`; số điện thoại đưa vào constructor.

## 2. Quên `public`

Sai, file `brokenPublic/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        new SmsNotifier().send("hi");
    }
}

interface Notifier {
    void send(String message);
}

class SmsNotifier implements Notifier {
    @Override
    void send(String message) {
        System.out.println(message);
    }
}
```

```text
error: send(String) in SmsNotifier cannot implement send(String) in Notifier
```

Vì sao: phương thức của interface là `public`, bản cài đặt không được hẹp hơn. Cách sửa: `public void send(...)`.

## 3. `new` một interface hay abstract class

Sai, file `brokenNew/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Shape shape = new Shape();
        System.out.println(shape);
    }
}

abstract class Shape {
    abstract double area();
}
```

```text
error: Shape is abstract; cannot be instantiated
```

Vì sao: `area` chưa có nội dung, tạo ra rồi gọi thì chạy gì? Cách sửa: tạo đối tượng của lớp con.

# Tóm tắt

- Interface nêu việc phải làm được; lớp `implements` và viết đủ bằng phương thức `public`.
- Nhận interface qua constructor thì đổi cách làm mà không sửa chỗ dùng.
- `default` là bản viết sẵn trong interface.
- Abstract class khi các lớp con chung dữ liệu hoặc trình tự; mặc định hãy chọn interface.

Bài tiếp theo: `022-enums` — một kiểu chỉ có vài giá trị cho phép.
