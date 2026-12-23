---
title: "Kiểu định nghĩa bean: quét thành phần và @Bean"
track: java/spring
level: L1
prereqs:
  - tracks/java/spring/L1-junior/001-spring-context
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-framework/reference/core/beans.html
  - https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html  # @Component, @Service, @Repository, @ComponentScan, bộ lọc
  - https://docs.spring.io/spring-framework/reference/core/beans/java/configuration-annotation.html  # @Configuration, @Bean gọi lẫn nhau, proxyBeanMethods
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng `@ComponentScan` và các annotation thành phần.
2. Viết phương thức `@Bean` cho lớp bạn không sửa được.
3. Chọn cách khai báo phù hợp cho từng trường hợp.
4. Giải thích vì sao `@Bean` trong `@Configuration` khác trong `@Component`.

# Giải thích

Bài 001 liệt kê từng lớp khi tạo context. Ứng dụng thật có hàng trăm lớp, và có những đối tượng như `Clock` mà bạn không gắn gì lên được.

## 1. Quét thành phần

Gắn `@Component` lên lớp, và `@ComponentScan` lên một lớp cấu hình. Spring tìm mọi lớp được gắn trong **package của lớp cấu hình và các package con**.

`@Service`, `@Repository`, `@Controller` là các biến thể của `@Component`: cùng được quét, khác ở ý nghĩa cho người đọc (và `@Repository` còn giúp chuyển đổi lỗi truy cập dữ liệu).

Tên mặc định của bean là tên lớp viết thường chữ đầu: `OrderRepository` thành `orderRepository`.

## 2. Phương thức `@Bean`

```java
@Configuration
class AppConfig {
    @Bean
    Clock clock() {
        return Clock.fixed(...);
    }
}
```

Giá trị trả về là bean, tên là tên phương thức. Tham số của phương thức được tiêm như tham số constructor. Dùng khi lớp đến từ thư viện, hoặc khi việc tạo cần tính toán.

| | `@Component` + quét | `@Bean` |
|---|---|---|
| Dùng cho | lớp của bạn | lớp thư viện, hoặc tạo có điều kiện, có tham số |
| Ghi ở đâu | trên lớp | trong lớp cấu hình |

## 3. `@Configuration` giữ singleton

Trong lớp `@Configuration`, nếu một phương thức `@Bean` gọi phương thức `@Bean` khác, Spring chặn lời gọi và trả bean đã có. Trong lớp `@Component` thì đó là lời gọi Java thường: mỗi lần một đối tượng mới. Chế độ sau gọi là **lite mode**.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): báo cáo có đồng hồ cố định

`demo/Main.java`:

```java
package demo;

import java.time.Clock;
import java.time.Instant;
import java.time.ZoneOffset;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;
import org.springframework.stereotype.Repository;
import org.springframework.stereotype.Service;

@Repository
class OrderRepository {
    int count() {
        return 3;
    }
}

@Service
class ReportService {
    private final OrderRepository orders;
    private final Clock clock;

    ReportService(OrderRepository orders, Clock clock) {
        this.orders = orders;
        this.clock = clock;
    }

    String report() {
        return Instant.now(clock) + ": " + orders.count() + " đơn";
    }
}

@Configuration
@ComponentScan
class AppConfig {
    @Bean
    Clock clock() {
        return Clock.fixed(Instant.parse("2026-01-01T00:00:00Z"), ZoneOffset.UTC);
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            System.out.println(context.getBean(ReportService.class).report());
            for (String name : new String[] {"orderRepository", "reportService", "clock"}) {
                System.out.println(name + " -> " + context.getBean(name).getClass().getSimpleName());
            }
        }
    }
}
```

```
2026-01-01T00:00:00Z: 3 đơn
orderRepository -> OrderRepository
reportService -> ReportService
clock -> FixedClock
```

- `OrderRepository` và `ReportService` được quét.
- `Clock` là lớp của JDK nên khai bằng `@Bean`. Cố định thời gian làm output lặp lại được, và đó cũng là cách test code có ngày giờ.
- `ReportService` không biết bean nào đến từ đâu.

## Cùng làm (We Do): hét to tiếng Việt

```java
@____
class Shouter { ... }          // cần một Locale

@Configuration
@ComponentScan
class AppConfig {
    @____
    Locale locale() {
        return Locale.forLanguageTag("vi-VN");
    }
}
```

Gợi ý: một lớp của bạn, một lớp của JDK.

Đáp án: `Component`, `Bean`.

```
XIN CHÀO
```

## Tự làm (You Do)

1. Đặt tên bean bằng `@Component("vat")` rồi kiểm tra `containsBean` với ba tên (`youDo1/`).
2. Phương thức `@Bean` `retryPolicy` nhận `Duration` từ một `@Bean` khác qua tham số (`youDo2/`).
3. Cấu hình cho test: quét như thường nhưng loại `RealSender` và đăng ký bản giả (`youDo3/`).

```
vat: true
taxRule: false
stockKeeper: true
```

```
RetryPolicy[attempts=3, delay=PT2S]
```

```
sender giả
```

# Lỗi hay gặp

**Lớp không được quét** (`brokenNotScanned/Main.java`): `OrderRepository` quên `@Repository`.

```
UnsatisfiedDependencyException
nguyên nhân: No qualifying bean of type 'brokenNotScanned.OrderRepository' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
```

Ba nguyên nhân cần kiểm theo thứ tự: lớp có annotation chưa, có nằm dưới package được quét không, có bị profile loại không (bài 004).

**`@Bean` trong `@Component`** (`misconceptionLite/Main.java`): hai lớp cấu hình giống nhau, chỉ khác annotation, và `holder()` gọi `pool()`.

```
FullConfig: holder dùng đúng bean pool? true
LiteConfig: holder dùng đúng bean pool? false
```

Lite mode tạo pool thứ hai nằm ngoài container, và không có lỗi nào báo. Dùng `@Configuration`, hoặc nhận pool qua tham số: `Holder holder(Pool pool)`.

Hai lỗi khác:

- **Đặt lớp chạy ở package gốc (default package).** Quét từ đó sẽ quét mọi thứ trên classpath. Luôn có package.
- **Vừa `@Component` vừa `@Bean` cho cùng một lớp.** Thành hai bean cùng kiểu, và tham số kiểu đó không biết chọn cái nào.

# Tóm tắt

- `@ComponentScan` tìm `@Component` và các biến thể từ package đó trở xuống.
- `@Bean` cho lớp bạn không sửa được hoặc cần logic khi tạo.
- Chỉ `@Configuration` giữ singleton khi phương thức `@Bean` gọi nhau.
- Nhận phụ thuộc qua tham số của phương thức `@Bean` là cách rõ nhất.

Bài tiếp theo: `003-spring-beans-scopes`, bean sống bao lâu.
