---
title: "Mini-project: dịch vụ cấu hình"
track: java/spring
level: L1
prereqs:
  - tracks/java/spring/L1-junior/001-spring-context
  - tracks/java/spring/L1-junior/002-spring-beans-def
  - tracks/java/spring/L1-junior/003-spring-beans-scopes
  - tracks/java/spring/L1-junior/004-spring-profiles
  - tracks/java/spring/L1-junior/005-spring-events
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-framework/reference/core/beans.html  # IoC container
  - https://docs.spring.io/spring-framework/reference/core/beans/environment.html  # Environment, profile
  - https://docs.spring.io/spring-framework/reference/core/beans/context-introduction.html  # sự kiện ứng dụng
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép bean, profile, `Environment` và sự kiện thành một dịch vụ nhỏ.
2. Tiêm một danh sách các bản cài đặt có thứ tự.
3. Cho phép đè cấu hình lúc chạy và ghi lại thay đổi.
4. Kiểm cấu hình sớm và không làm lộ bí mật.

# Giải thích

Năm bài trước cho đủ mảnh. Dịch vụ cấu hình trả lời câu hỏi "giá trị của khóa này là gì" từ nhiều nguồn:

```text
giá trị đặt lúc chạy (set)   thắng tất cả
Environment (-D, biến môi trường)        @Order(1)
mặc định theo profile dev / prod         @Order(2)
```

Ý mới duy nhất: **tiêm một `List`**. Một tham số `List<ConfigSource>` nhận mọi bean kiểu `ConfigSource`, sắp theo `@Order`. Thêm nguồn mới chỉ là thêm một lớp, `ConfigService` không đổi.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): dựng từng lớp

Hợp đồng chung:

`demo/ConfigSource.java`:

```java
package demo;

import java.util.Optional;

interface ConfigSource {
    Optional<String> get(String key);
}
```

Hai nguồn mặc định, mỗi profile một cái, và nguồn đọc `Environment`:

`demo/DefaultSources.java`:

```java
package demo;

import java.util.Map;
import java.util.Optional;
import org.springframework.context.annotation.Profile;
import org.springframework.core.annotation.Order;
import org.springframework.stereotype.Component;

@Component
@Profile("dev")
@Order(2)
class DevDefaults implements ConfigSource {
    public Optional<String> get(String key) {
        return Optional.ofNullable(Map.of("shop.page-size", "5", "shop.mailer", "console").get(key));
    }
}

@Component
@Profile("prod")
@Order(2)
class ProdDefaults implements ConfigSource {
    public Optional<String> get(String key) {
        return Optional.ofNullable(Map.of("shop.page-size", "50", "shop.mailer", "smtp").get(key));
    }
}
```

`demo/EnvironmentSource.java`:

```java
package demo;

import java.util.Optional;
import org.springframework.core.annotation.Order;
import org.springframework.core.env.Environment;
import org.springframework.stereotype.Component;

@Component
@Order(1)
class EnvironmentSource implements ConfigSource {
    private final Environment environment;

    EnvironmentSource(Environment environment) {
        this.environment = environment;
    }

    public Optional<String> get(String key) {
        return Optional.ofNullable(environment.getProperty(key));
    }
}
```

Dịch vụ: duyệt nguồn, lấy giá trị đầu tiên có.

`demo/ConfigService.java`:

```java
package demo;

import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.concurrent.ConcurrentHashMap;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;

@Service
class ConfigService {
    private final List<ConfigSource> sources;
    private final ApplicationEventPublisher events;
    private final Map<String, String> overrides = new ConcurrentHashMap<>();

    ConfigService(List<ConfigSource> sources, ApplicationEventPublisher events) {
        this.sources = sources;
        this.events = events;
    }

    Optional<String> get(String key) {
        String override = overrides.get(key);
        if (override != null) {
            return Optional.of(override);
        }
        return sources.stream().map(source -> source.get(key)).flatMap(Optional::stream).findFirst();
    }

    String require(String key) {
        return get(key).orElseThrow(() -> new IllegalStateException("thiếu cấu hình " + key));
    }

    int getInt(String key) {
        String value = require(key);
        try {
            return Integer.parseInt(value);
        } catch (NumberFormatException error) {
            throw new IllegalStateException(key + " phải là số, đang là '" + value + "'", error);
        }
    }

    void set(String key, String value) {
        String before = get(key).orElse(null);
        overrides.put(key, value);
        if (!Objects.equals(before, value)) {
            events.publishEvent(new ConfigChanged(key, before, value));
        }
    }
}
```

Ba quyết định: `require` và `getInt` báo lỗi có tên khóa; `set` chỉ phát sự kiện khi giá trị thật sự đổi; bảng `overrides` dùng `ConcurrentHashMap` vì service là singleton, nhiều luồng dùng chung.

Sự kiện và người nghe:

`demo/ConfigChanged.java`:

```java
package demo;

record ConfigChanged(String key, String before, String after) {}
```

`demo/AuditListener.java`:

```java
package demo;

import org.springframework.context.event.EventListener;
import org.springframework.stereotype.Component;

@Component
class AuditListener {
    @EventListener
    void on(ConfigChanged event) {
        System.out.println("đổi " + event.key() + ": " + event.before() + " -> " + event.after());
    }
}
```

Cấu hình chỉ có việc quét package:

`demo/AppConfig.java`:

```java
package demo;

import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;

@Configuration
@ComponentScan
class AppConfig {}
```

Chạy cả hai môi trường:

`demo/Main.java`:

```java
package demo;

import java.util.List;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public class Main {
    public static void main(String[] args) {
        for (String profile : List.of("dev", "prod")) {
            System.out.println("== " + profile);
            var context = new AnnotationConfigApplicationContext();
            context.getEnvironment().setActiveProfiles(profile);
            context.register(AppConfig.class);
            context.refresh();

            ConfigService config = context.getBean(ConfigService.class);
            System.out.println("page-size: " + config.getInt("shop.page-size"));
            System.out.println("mailer: " + config.require("shop.mailer"));
            config.set("shop.page-size", "30");
            config.set("shop.page-size", "30");
            System.out.println("page-size mới: " + config.getInt("shop.page-size"));
            context.close();
        }
    }
}
```

```
== dev
page-size: 5
mailer: console
đổi shop.page-size: 5 -> 30
page-size mới: 30
== prod
page-size: 50
mailer: smtp
đổi shop.page-size: 50 -> 30
page-size mới: 30
```

Mỗi môi trường chỉ có một dòng "đổi": lần `set` thứ hai cùng giá trị không phát gì.

## Cùng làm (We Do): thêm nguồn thứ ba

Một nguồn đọc từ `Map` cho test, ưu tiên hơn mọi nguồn khác trừ `set`. Điền:

```java
@Component
@Order(____)
class TestSource implements ____ {
    public Optional<String> get(String key) {
        return Optional.ofNullable(Map.of("shop.mailer", "fake").get(key));
    }
}
```

Gợi ý: số nhỏ hơn đứng trước; `Environment` đang là 1.

Đáp án: `0`, `ConfigSource`. Không phải sửa `ConfigService`.

## Tự làm (You Do)

1. Khi in cấu hình, thay giá trị của khóa kết thúc bằng `password`, `secret`, `token`, `key` bằng `***` (`youDo1/`).
2. Kiểm mọi khóa một lần theo bảng luật, trả danh sách khóa sai hoặc thiếu (`youDo2/`).
3. Một listener chỉ ghi lịch sử cho khóa bắt đầu bằng `shop.` (`youDo3/`).

```
shop.api-key = ***
shop.page-size = 20
```

```
sai hoặc thiếu: [shop.page-size, shop.url]
```

```
lịch sử: [shop.page-size]
```

# Lỗi hay gặp

**Tưởng thiếu bean thì danh sách tiêm sẽ làm hỏng khởi động** (`misconceptionNoSource/Main.java`):

```
số nguồn: 0
context vẫn khởi động
```

Danh sách rỗng vẫn hợp lệ khi tiêm qua constructor; trường gắn `@Autowired` thì ngược lại, thiếu bean là `UnsatisfiedDependencyException`. Nếu quên `@Component` trên mọi nguồn, lỗi chỉ lộ khi có người xin khóa. Nếu cần ít nhất một, kiểm trong constructor.

**Tưởng thứ tự đăng ký quyết định thứ tự trong danh sách** (`misconceptionOrder/Main.java`):

```
danh sách được tiêm: [ghi đè, mặc định]
đăng ký Defaults trước, Overrides vẫn đứng đầu nhờ @Order
```

`@Order` quyết định, hãy ghi nó thay vì dựa vào may rủi.

**Giá trị không đổi được kiểu** (`brokenBadNumber/Main.java`): `shop.page-size` là chữ.

```
ConversionFailedException
```

Đọc và đổi kiểu mọi khóa quan trọng ngay lúc khởi động, để lỗi hiện ra khi triển khai, không phải lúc khách bấm nút.

Hai lỗi nữa: ghi giá trị bí mật vào nhật ký thay đổi (`AuditListener` cần dùng cách che ở You Do 1), và quên rằng `set` chỉ sống trong bộ nhớ: khởi động lại là mất.

# Tóm tắt

- `List<Interface>` nhận mọi bản cài đặt, sắp theo `@Order`.
- Profile chọn bộ mặc định, `Environment` đè lên, `set` đè trên cùng.
- Phát sự kiện khi giá trị đổi để tách phần ghi nhật ký.
- Kiểm kiểu sớm, che bí mật.

Bài tiếp theo: `007-spring-aop`, thêm hành vi quanh phương thức.
