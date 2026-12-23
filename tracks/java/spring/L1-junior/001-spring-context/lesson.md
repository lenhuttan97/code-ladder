---
title: "Spring Context và IoC container"
track: java/spring
level: L1
prereqs:
  - tracks/java/core/L1-junior/012-classes-and-objects
  - tracks/java/core/L1-junior/021-interfaces-and-abstract-classes
  - tracks/java/core/L1-junior/023-exceptions
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-framework/reference/core/beans.html  # mục lục phần IoC container (Spring Framework 7)
  - https://docs.spring.io/spring-framework/reference/core/beans/basics.html  # container, bean, ApplicationContext
  - https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html  # inject qua constructor, lời khuyên của nhóm Spring, phụ thuộc vòng
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo bean và lấy chúng từ `ApplicationContext`.
2. Viết lớp nhận phụ thuộc qua constructor.
3. Thay bản cài đặt mà không sửa lớp dùng nó.
4. Đọc ba lỗi khởi động hay gặp: thiếu bean, thừa bean, phụ thuộc vòng.

# Giải thích

`java/core#021` cho `OrderService` nhận một `Notifier` qua constructor, và `main` tự `new` rồi nối chúng. Ứng dụng có năm lớp thì còn dễ; năm mươi lớp thì phần nối trở thành một việc riêng. **Spring** làm việc đó.

## 1. Bean và container

**Bean** là một đối tượng do Spring tạo và quản lý. **IoC container** là phần của Spring giữ các bean: nó đọc danh sách lớp bạn khai báo, tạo đối tượng theo đúng thứ tự và đưa bean này vào bean kia. **IoC** (inversion of control) nghĩa là lớp của bạn không tự đi tìm hay tự tạo thứ nó cần; việc đó bị đảo ra ngoài.

`ApplicationContext` là interface của container. `AnnotationConfigApplicationContext` là bản khởi tạo từ các lớp Java:

```java
var context = new AnnotationConfigApplicationContext(EmailNotifier.class, OrderService.class);
OrderService orders = context.getBean(OrderService.class);
```

## 2. Dependency injection qua constructor

Lớp chỉ khai báo thứ nó cần trong constructor. Khi một lớp có đúng một constructor, Spring dùng nó và tìm bean cho từng tham số theo **kiểu**. Không cần `@Autowired`.

Tài liệu Spring khuyên dùng constructor cho phụ thuộc bắt buộc: trường có thể `final`, đối tượng tạo xong là đủ dùng, và khi test bạn đưa bản giả vào bằng `new` như Java thường.

## 3. Một bean mỗi loại, dùng chung

Mặc định mỗi bean là **singleton**: container tạo một đối tượng và đưa chính nó cho mọi nơi cần. Bài 003 bàn các phạm vi khác.

# Ví dụ

Chạy `bash code/run.sh`. Script biên dịch từng thư mục con (mỗi thư mục là một package, điểm vào là `Main.java`) với Spring Framework 7.1.1 khai báo trong `pom.xml`, rồi so output. Cần JDK 21 và Maven; hoặc dùng image Docker có sẵn Maven và JDK.

## Ví dụ mẫu (I Do): đặt hàng và thông báo

`demo/Main.java`:

```java
package demo;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

interface Notifier {
    void send(String message);
}

class EmailNotifier implements Notifier {
    public void send(String message) {
        System.out.println("email: " + message);
    }
}

class OrderService {
    private final Notifier notifier;

    OrderService(Notifier notifier) {
        this.notifier = notifier;
    }

    void place(String item) {
        notifier.send("đã đặt " + item);
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(EmailNotifier.class, OrderService.class)) {
            OrderService orders = context.getBean(OrderService.class);
            orders.place("sách");
            System.out.println("cùng một đối tượng: " + (orders == context.getBean(OrderService.class)));
        }
    }
}
```

```
email: đã đặt sách
cùng một đối tượng: true
```

Trình tự bên trong:

1. Container nhận hai lớp. `OrderService` cần một `Notifier`.
2. Trong các bean, `EmailNotifier` là `Notifier`, nên được tạo trước.
3. `OrderService` được tạo với đối tượng đó.
4. Gọi `getBean` lần hai vẫn ra đối tượng cũ.

`OrderService` không nhắc tới `EmailNotifier` ở đâu. Đổi sang SMS chỉ là đổi lớp đăng ký với container. `try` đóng context khi xong.

Chú ý tên: `getBean` ở `main` là để khởi động ứng dụng. Các lớp nghiệp vụ không gọi nó; chúng nhận qua constructor.

## Cùng làm (We Do): tính tiền có thuế

Điền chỗ trống:

```java
class Checkout {
    private final TaxRule tax;

    Checkout(____ tax) {
        this.tax = ____;
    }

    long total(long price) {
        return price + tax.taxOf(price);
    }
}

// trong main
var context = new AnnotationConfigApplicationContext(____.class, Checkout.class);
```

Gợi ý: container chỉ đưa được thứ nó biết.

Đáp án: `TaxRule`, `tax`, `TaxRule`. Với giá 100000 và thuế 8%:

```
tổng: 108000
```

## Tự làm (You Do)

1. `Receipt` cần cả `Greeter` và `PriceFormatter`. Đăng ký ba lớp theo thứ tự bất kỳ và giải thích vì sao thứ tự không quan trọng (`youDo1/`).
2. Có hai `Notifier`. Dùng `@Primary` để một cái là mặc định, và đếm số bean kiểu `Notifier` (`youDo2/`).
3. Đăng ký `RecordingNotifier` thay cho email để kiểm tra `OrderService` gửi đúng nội dung (`youDo3/`).

```
Chào Code Ladder, tổng: 90000 đ
```

```
mặc định: sms
số bean Notifier: 2
```

```
đã ghi: [đã đặt bút]
```

# Lỗi hay gặp

Ba thư mục `broken…` bắt `BeansException`, in tên lỗi và nguyên nhân gốc rồi thoát với mã 1.

**Thiếu bean** (`brokenMissing/Main.java`): `OrderService` cần `Notifier` nhưng chỉ `OrderService` được đăng ký.

```
UnsatisfiedDependencyException
nguyên nhân: No qualifying bean of type 'brokenMissing.Notifier' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
```

Đọc từ dưới lên: cần kiểu `Notifier`, tìm được 0. Đăng ký một lớp implement nó. Viết `class EmailNotifier implements Notifier` mà quên đăng ký thì vẫn là 0.

**Hai bean cùng kiểu** (`brokenTwo/Main.java`):

```
UnsatisfiedDependencyException
nguyên nhân: No qualifying bean of type 'brokenTwo.Notifier' available: expected single matching bean but found 2: emailNotifier,smsNotifier
```

Spring không đoán. Dùng `@Primary`, hoặc `@Qualifier("smsNotifier")` ở tham số, hoặc chỉ đăng ký một cái theo môi trường (bài 004).

**Phụ thuộc vòng** (`brokenCycle/Main.java`): `OrderService` cần `StockService`, `StockService` lại cần `OrderService`.

```
UnsatisfiedDependencyException
nguyên nhân: BeanCurrentlyInCreationException
```

Với constructor, không cái nào tạo được trước. Đây là dấu hiệu thiết kế: tách phần cả hai cùng cần ra một lớp thứ ba.

Thêm một hiểu sai: **viết `new EmailNotifier()` ngay trong `OrderService`.** Chương trình chạy, nhưng Spring không biết đối tượng đó, bạn không thay được bản giả khi test.

# Tóm tắt

- Container tạo bean và nối chúng theo kiểu.
- Khai báo phụ thuộc bằng constructor, trường `final`.
- Mặc định một đối tượng dùng chung cho mỗi bean.
- Thiếu, thừa hay vòng đều báo ngay lúc khởi động.

Bài tiếp theo: `002-spring-beans-def`, khai báo bean mà không phải liệt kê từng lớp.
