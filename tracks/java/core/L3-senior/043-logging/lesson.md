---
title: "Logging: SLF4J và Logback, ghi đủ mà không lộ"
track: java/core
level: L3
prereqs:
  - tracks/java/core/L2-mid/032-maven
  - tracks/java/core/L2-mid/037-mini-project-task-manager-file
status: verified
scene3d: null
sources:
  - https://www.slf4j.org/manual.html
  - https://logback.qos.ch/manual/configuration.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghi log bằng SLF4J với mức phù hợp và tham số `{}`.
2. Cấu hình Logback: định dạng, mức theo class, mức từ biến môi trường.
3. Gắn mã request vào mọi dòng log bằng MDC.
4. Không để lọt dữ liệu nhạy cảm và dòng log giả.

# Giải thích

`System.out.println` không có thời gian, không có mức, không tắt được từng phần. Khi sự cố xảy ra lúc 2 giờ sáng, log là thứ duy nhất kể lại chuyện đã xảy ra.

## Mặt trước và động cơ

- **SLF4J** là các interface mà code của bạn gọi.
- **Logback** (hoặc Log4j2) là phần thực hiện: ghi đi đâu, dạng gì.

Code chỉ phụ thuộc SLF4J, nên đổi động cơ không phải sửa code.

## Chọn mức

| Mức | Khi nào | Trên máy thật |
|---|---|---|
| `ERROR` | Một việc thất bại và cần người xem | Bật, có cảnh báo |
| `WARN` | Bất thường nhưng tự xử lý được | Bật |
| `INFO` | Mốc nghiệp vụ: đơn được tạo, job xong | Bật |
| `DEBUG` | Chi tiết để tìm lỗi | Tắt, bật khi cần |

# Ví dụ

Project Maven nằm trong `app/`. `app/pom.xml` khai báo SLF4J để viết code, Logback chỉ cần lúc chạy:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>shop</groupId>
  <artifactId>logging-demo</artifactId>
  <version>1.0</version>

  <properties>
    <maven.compiler.release>21</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>

  <dependencies>
    <dependency>
      <groupId>org.slf4j</groupId>
      <artifactId>slf4j-api</artifactId>
      <version>2.0.20</version>
    </dependency>
    <dependency>
      <groupId>ch.qos.logback</groupId>
      <artifactId>logback-classic</artifactId>
      <version>1.5.38</version>
      <scope>runtime</scope>
    </dependency>
  </dependencies>

  <build>
    <plugins>
      <plugin>
        <groupId>org.codehaus.mojo</groupId>
        <artifactId>exec-maven-plugin</artifactId>
        <version>3.5.0</version>
      </plugin>
    </plugins>
  </build>
</project>
```

## Ví dụ mẫu (I Do)

Cấu hình, `app/src/main/resources/logback.xml`:

```xml
<configuration>
  <appender name="CONSOLE" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %logger{0} [%X{requestId}] %msg%n%ex{1}</pattern>
    </encoder>
  </appender>

  <logger name="shop.Payment" level="DEBUG" />

  <root level="${LOG_LEVEL:-INFO}">
    <appender-ref ref="CONSOLE" />
  </root>
</configuration>
```

- `%logger{0}` là tên class, `%X{requestId}` lấy từ MDC, `%ex{1}` in một dòng của stack trace cho gọn. Máy thật thì in đủ và thêm `%d` cho thời gian.
- `shop.Payment` bật `DEBUG` riêng; phần còn lại theo biến môi trường `LOG_LEVEL`, mặc định `INFO`.

`app/src/main/java/shop/Payment.java`:

```java
package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

class Payment {
    private static final Logger log = LoggerFactory.getLogger(Payment.class);

    void charge(int orderId, String cardNumber, int amount) {
        log.debug("charging order {} on card {}", orderId, mask(cardNumber));
        if (amount > 50_000) {
            throw new IllegalStateException("limit exceeded");
        }
    }

    static String mask(String cardNumber) {
        return "****" + cardNumber.substring(cardNumber.length() - 4);
    }
}
```

`app/src/main/java/shop/Demo.java`:

```java
package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.slf4j.MDC;

public class Demo {
    private static final Logger log = LoggerFactory.getLogger(Demo.class);

    public static void main(String[] args) {
        MDC.put("requestId", "r-17");
        try {
            log.debug("not shown: the root level is INFO");
            log.info("order {} received, {} items", 42, 3);
            new Payment().charge(42, "4111111111111234", 90_000);
        } catch (IllegalStateException error) {
            log.error("order {} failed", 42, error);
        } finally {
            MDC.clear();
        }
    }
}
```

`demo.sh` nạp `app.inc`, chép project ra thư mục tạm rồi chạy bằng `mvn compile exec:java`:

```
INFO  Demo [r-17] order 42 received, 3 items
DEBUG Payment [r-17] charging order 42 on card ****1234
ERROR Demo [r-17] order 42 failed
java.lang.IllegalStateException: limit exceeded
	at shop.Payment.charge(Payment.java:12)
```

- Dòng `DEBUG` của `Demo` bị tắt, của `Payment` thì hiện.
- `[r-17]` có ở mọi dòng dù `Payment` không biết gì về request. **MDC** gắn dữ liệu vào luồng đang chạy; nhớ `clear` trong `finally`, vì luồng của thread pool được dùng lại cho khách khác.
- Đối số cuối là exception thì SLF4J tự in stack trace, không cần `{}` cho nó.

Đổi mức mà không sửa code (`level_from_outside.sh` đặt `LOG_LEVEL=ERROR`):

```
DEBUG Payment [r-17] charging order 42 on card ****1234
ERROR Demo [r-17] order 42 failed
java.lang.IllegalStateException: limit exceeded
	at shop.Payment.charge(Payment.java:12)
```

## Cùng làm (We Do): sửa dòng log

Đồng nghiệp viết:

```java
log.error("Login failed for " + email + " with password " + password + ": " + e.getMessage());
```

Điền chỗ trống:

```java
log.____("login failed for user {}", ____, ____);
```

Gợi ý: gõ sai mật khẩu có phải sự cố cần người dậy lúc nửa đêm không? Làm sao giữ được stack trace?

Đáp án: `log.warn("login failed for user {}", userId, e)`. Không bao giờ ghi mật khẩu, kể cả mật khẩu sai, vì nó thường chỉ lệch một ký tự. Ghi mã người dùng thay cho email.

## Tự làm (You Do)

1. Thêm `%d{HH:mm:ss.SSS}` và `[%thread]` vào mẫu, chạy lại `demo.sh`.
2. Đoán trước: `misconceptions.sh` dưới đây in dòng nào, bỏ dòng nào?
3. Viết ba dòng log `INFO` cho nghiệp vụ "đổi mật khẩu". Dòng nào giúp điều tra khi khách nói "tôi không đổi"?

Gợi ý bài 3: ghi mã người dùng, thời điểm, địa chỉ IP hoặc thiết bị, kết quả. Không ghi mật khẩu cũ hay mới.

# Lỗi hay gặp

`app/src/main/java/shop/Misconceptions.java` gom ba lỗi:

```java
package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Misconceptions {
    private static final Logger log = LoggerFactory.getLogger(Misconceptions.class);
    private static int calls = 0;

    static String expensive() {
        calls++;
        return "big report";
    }

    public static void main(String[] args) {
        log.debug("report: " + expensive());
        log.debug("report: {}", expensive());
        System.out.println("built although DEBUG is off: " + calls + " times");
        log.atDebug().addArgument(() -> expensive()).log("report: {}");
        System.out.println("with a supplier, still: " + calls + " times");

        Exception error = new IllegalStateException("disk full");
        log.error("save failed: {}", error.getMessage());
        log.error("save failed", error);

        String userName = "lan\nERROR Payment [r-1] fake line";
        log.info("login by {}", userName);
        log.info("login by {}", userName.replaceAll("[\\r\\n]", "_"));
    }
}
```

```
built although DEBUG is off: 2 times
with a supplier, still: 2 times
ERROR Misconceptions [] save failed: disk full
ERROR Misconceptions [] save failed
java.lang.IllegalStateException: disk full
	at shop.Misconceptions.main(Misconceptions.java:22)
INFO  Misconceptions [] login by lan
ERROR Payment [r-1] fake line
INFO  Misconceptions [] login by lan_ERROR Payment [r-1] fake line
```

## 1. Nghĩ rằng `{}` hoãn được mọi phép tính

`{}` chỉ hoãn việc **ghép chuỗi**. `expensive()` vẫn chạy trước khi gọi `debug`, nên bị tính hai lần dù `DEBUG` đang tắt.

Sửa: `log.atDebug().addArgument(() -> ...)`, hoặc `if (log.isDebugEnabled())`.

## 2. Chỉ ghi `getMessage()`

"disk full" ở dòng nào, gọi từ đâu? Mất stack trace là mất manh mối.

Sửa: truyền cả exception làm đối số cuối.

## 3. Ghi thẳng dữ liệu người dùng

Tên đăng nhập chứa ký tự xuống dòng đã tạo ra một dòng `ERROR` giả. Đây là **log injection**.

Sửa: bỏ ký tự xuống dòng, hoặc ghi log dạng JSON, vì khi đó ký tự này được mã hóa.

## 4. Vừa ghi log vừa ném lại

Mỗi tầng `catch`, ghi `ERROR`, rồi `throw` thì một lỗi thành năm đoạn stack trace.

Sửa: ghi ở **một** chỗ, nơi lỗi được xử lý cuối cùng.

# Tóm tắt

- Code gọi SLF4J; Logback quyết định ghi thế nào.
- `ERROR` là cần người xem; `INFO` là mốc nghiệp vụ.
- Exception là đối số cuối để giữ stack trace.
- MDC gắn mã request; nhớ dọn.
- Không ghi mật khẩu, thẻ, token; lọc ký tự xuống dòng.

Bài tiếp theo: `044-mini-project-invoice-generator`, ghép mọi thứ thành máy xuất hóa đơn.
