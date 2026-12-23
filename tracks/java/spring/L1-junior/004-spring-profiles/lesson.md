---
title: "Profiles, Environment và thuộc tính"
track: java/spring
level: L1
prereqs:
  - tracks/java/spring/L1-junior/003-spring-beans-scopes
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-framework/reference/core/beans.html  # mục lục phần IoC container
  - https://docs.spring.io/spring-framework/reference/core/beans/environment.html  # @Profile, profile mặc định, spring.profiles.active, PropertySource
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn bean theo môi trường bằng `@Profile`.
2. Bật profile từ dòng lệnh hoặc từ code.
3. Đọc cấu hình qua `Environment` và `@PropertySource`.
4. Biết nguồn nào thắng khi một khóa được khai hai nơi.

# Giải thích

Bài 001 cho thấy thay bản cài đặt chỉ cần đăng ký lớp khác. Giờ việc chọn đó phụ thuộc môi trường: máy lập trình viên in email ra màn hình, máy thật gửi qua SMTP.

## 1. Profile

**Profile** là một nhãn môi trường. `@Profile("prod")` trên lớp (hoặc phương thức `@Bean`) nghĩa là bean chỉ tồn tại khi `prod` đang bật. `@Profile("!prod")` là ngược lại.

Bật profile bằng:

- thuộc tính `-Dspring.profiles.active=prod` (hoặc biến môi trường `SPRING_PROFILES_ACTIVE`);
- `context.getEnvironment().setActiveProfiles("prod")` **trước** `refresh()`.

Không bật gì thì profile tên `default` được coi là bật.

## 2. Environment

`Environment` gom mọi nguồn cấu hình thành một chỗ tra theo khóa: thuộc tính JVM (`-D`), biến môi trường, và file bạn thêm bằng `@PropertySource`.

```java
env.getProperty("shop.page-size", Integer.class)   // đổi kiểu
env.getProperty("shop.currency", "VND")            // có giá trị dự phòng
env.getRequiredProperty("shop.api-key")            // thiếu thì ném lỗi
```

## 3. Ai thắng

Các nguồn được xếp thứ tự; nguồn đứng trước thắng. Thuộc tính JVM và biến môi trường đứng trước file của `@PropertySource`, nên bạn đè cấu hình lúc chạy mà không sửa file.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): một cửa hàng, hai môi trường

`demo/app.properties`:

```properties
shop.name=Cửa hàng Code Ladder
shop.page-size=20
```

`demo/Main.java`:

```java
// Run with: java -Dspring.profiles.active=prod -Dshop.page-size=50
package demo;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;
import org.springframework.context.annotation.PropertySource;
import org.springframework.core.env.Environment;

interface Mailer {
    String describe();
}

@Profile("dev")
class ConsoleMailer implements Mailer {
    public String describe() {
        return "in ra màn hình";
    }
}

@Profile("prod")
class SmtpMailer implements Mailer {
    public String describe() {
        return "gửi qua SMTP";
    }
}

@Configuration
@PropertySource(value = "classpath:demo/app.properties", encoding = "UTF-8")
class AppConfig {}

public class Main {
    public static void main(String[] args) {
        try (var context =
                new AnnotationConfigApplicationContext(AppConfig.class, ConsoleMailer.class, SmtpMailer.class)) {
            Environment env = context.getEnvironment();
            System.out.println("profile: " + String.join(",", env.getActiveProfiles()));
            System.out.println("mailer: " + context.getBean(Mailer.class).describe());
            System.out.println("shop.name: " + env.getProperty("shop.name"));
            System.out.println("shop.page-size: " + env.getProperty("shop.page-size", Integer.class));
            System.out.println("shop.currency: " + env.getProperty("shop.currency", "VND"));
        }
    }
}
```

Dòng đầu `// Run with:` cho `run.sh` biết thêm `-Dspring.profiles.active=prod -Dshop.page-size=50`.

```
profile: prod
mailer: gửi qua SMTP
shop.name: Cửa hàng Code Ladder
shop.page-size: 50
shop.currency: VND
```

`page-size` trong file là 20 nhưng in ra 50: thuộc tính JVM thắng. `shop.currency` không có ở đâu nên dùng giá trị dự phòng.

## Cùng làm (We Do): lưu file ở đâu

```java
@Profile("____")
class CloudStorage implements Storage { ... }

@Profile("____")          // mọi môi trường còn lại
class LocalStorage implements Storage { ... }

var context = new AnnotationConfigApplicationContext();
context.getEnvironment().____(profile);
context.register(CloudStorage.class, LocalStorage.class);
context.____();
```

Gợi ý: đặt profile trước khi container tạo bean.

Đáp án: `prod`, `!prod`, `setActiveProfiles`, `refresh`.

```
prod -> cloud
test -> local
```

## Tự làm (You Do)

1. Một bean chỉ có mặt khi **không** đặt profile nào (`youDo1/`).
2. Thêm một `MapPropertySource` chứa giá trị mặc định ở cuối danh sách, chạy với `-Dshop.retries=5` (`youDo2/`).
3. Viết hàm trả danh sách khóa bắt buộc còn thiếu, để báo một lần thay vì lỗi từng cái (`youDo3/`).

```
không đặt profile, FakePayment có mặt: true
```

```
retries: 5
timeout: 10
```

```
thiếu: [shop.key, shop.region]
```

# Lỗi hay gặp

**Quên bật profile** (`brokenNoProfile/Main.java`): `ConsoleMailer` chỉ có ở `dev`, chạy không đặt gì.

```
UnsatisfiedDependencyException
nguyên nhân: No qualifying bean of type 'brokenNoProfile.Mailer' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
```

Lỗi giống thiếu bean ở bài 001. Khi gặp nó, in `env.getActiveProfiles()` trước.

**Thiếu khóa bắt buộc** (`brokenProperty/Main.java`):

```
IllegalStateException: Required key 'shop.api-key' not found
```

**Bật profile quá muộn** (`misconceptionLate/Main.java`): đặt profile sau khi context đã khởi động.

```
bật profile sau khi context đã chạy, AuditLog: 0
```

Không có lỗi, bean đơn giản là không có.

Một lỗi nữa: **để mật khẩu trong file `app.properties` rồi commit.** Bí mật đưa vào bằng biến môi trường hoặc kho bí mật của nơi triển khai.

# Tóm tắt

- `@Profile` chọn bean theo môi trường; bật trước khi `refresh`.
- `Environment` tra khóa từ nhiều nguồn, theo thứ tự ưu tiên.
- `-D` và biến môi trường đè file.
- `getRequiredProperty` để hỏng sớm.

Bài tiếp theo: `005-spring-events`, các bean nói chuyện mà không biết nhau.
