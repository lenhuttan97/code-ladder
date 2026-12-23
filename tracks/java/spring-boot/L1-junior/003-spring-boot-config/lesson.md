---
title: "Cấu hình với application.yaml và @ConfigurationProperties"
track: java/spring-boot
level: L1
prereqs:
  - tracks/java/spring-boot/L1-junior/002-spring-boot-autoconfig-conditions
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-boot/
  - https://docs.spring.io/spring-boot/reference/features/external-config.html  # thứ tự ưu tiên, application.yaml, tài liệu nhiều phần theo profile, @ConfigurationProperties, ràng buộc lỏng
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết `application.yaml` có phần riêng cho từng profile.
2. Đọc cấu hình vào record bằng `@ConfigurationProperties`.
3. Đè giá trị từ dòng lệnh.
4. Phát hiện khóa viết sai và giá trị sai kiểu.

# Giải thích

`java/spring#004` đọc từng khóa bằng `env.getProperty`. Với chục khóa, code đầy chuỗi và đổi kiểu. Boot gắn cả nhóm khóa vào một đối tượng.

## 1. `application.yaml`

Boot tự nạp `application.yaml` (hoặc `.properties`) trên classpath. Dấu `---` tách phần; phần có `spring.config.activate.on-profile: prod` chỉ áp dụng khi `prod` bật, và đè phần chung.

## 2. `@ConfigurationProperties`

```java
@ConfigurationProperties("shop")
record ShopProperties(String name, int pageSize, Duration timeout, List<String> channels) {}
```

`@EnableConfigurationProperties(ShopProperties.class)` biến nó thành bean. Khóa `page-size` gắn vào `pageSize` (**ràng buộc lỏng**: viết kebab-case trong file). `2s`, `500ms` đổi được thành `Duration`.

## 3. Thứ tự ưu tiên

Đối số dòng lệnh đè mọi file; biến môi trường cũng đè file. Phần profile đè phần chung.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): ba lần chạy, một file

`demo/resources/application.yaml`:

```yaml
shop:
  name: Cửa hàng Code Ladder
  page-size: 20
  timeout: 2s
  channels:
    - email
    - sms
---
spring:
  config:
    activate:
      on-profile: prod
shop:
  page-size: 50
```

`demo/Main.java`:

```java
package demo;

import java.time.Duration;
import java.util.List;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@ConfigurationProperties("shop")
record ShopProperties(String name, int pageSize, Duration timeout, List<String> channels) {}

@SpringBootApplication
@EnableConfigurationProperties(ShopProperties.class)
class Application {}

public class Main {
    static void show(String... args) {
        var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE);
        try (var context = builder.run(args)) {
            System.out.println(context.getBean(ShopProperties.class));
        }
    }

    public static void main(String[] args) {
        show();
        show("--spring.profiles.active=prod");
        show("--spring.profiles.active=prod", "--shop.page-size=5");
    }
}
```

```
ShopProperties[name=Cửa hàng Code Ladder, pageSize=20, timeout=PT2S, channels=[email, sms]]
ShopProperties[name=Cửa hàng Code Ladder, pageSize=50, timeout=PT2S, channels=[email, sms]]
ShopProperties[name=Cửa hàng Code Ladder, pageSize=5, timeout=PT2S, channels=[email, sms]]
```

Dòng 1 lấy phần chung; dòng 2 `prod` đổi `pageSize` thành 50, các khóa khác giữ nguyên; dòng 3 đối số dòng lệnh thắng.

## Cùng làm (We Do): cấu hình lồng nhau

```yaml
mail:
  host: smtp.example.com
  retry:
    attempts: 3
    delay: 500ms
```

```java
@ConfigurationProperties("____")
record MailProperties(String host, ____ retry) {
    record Retry(int attempts, ____ delay) {}
}
```

Gợi ý: tiền tố là khóa ngoài cùng; `500ms` là một khoảng thời gian.

Đáp án: `mail`, `Retry`, `Duration`.

```
MailProperties[host=smtp.example.com, retry=Retry[attempts=3, delay=PT0.5S]]
```

## Tự làm (You Do)

1. Giá trị mặc định bằng `@DefaultValue` (`youDo1/`).
2. Từ chối `page.size` ngoài 1–100 ngay lúc khởi động, bằng constructor gọn của record (`youDo2/`).
3. Dùng `${customer.name:khách}` trong file (`youDo3/`).

```
SearchProperties[limit=25, sortBy=name]
```

```
page.size=20
rejected: page.size must be between 1 and 100, got 500
```

```
Chào khách
Chào Code Ladder
```

# Lỗi hay gặp

**Khóa viết sai bị bỏ qua** (`misconceptionTypo/`): file ghi `page-sizes`, record có `pageSize`.

`misconceptionTypo/resources/application.yaml`:

```yaml
shop:
  page-sizes: 20
```

```
ShopProperties[pageSize=0]
```

Không lỗi nào, `int` nhận 0. Đặt `@DefaultValue` hợp lý và kiểm giá trị trong constructor.

**Sai kiểu** (`brokenType/`): `page-size: hai mươi`.

```
Error creating bean with name 'shop-brokenType.ShopProperties': Could not bind properties to 'ShopProperties' : prefix=shop, ignoreInvalidFields=false, ignoreUnknownFields=true
NumberFormatException: For input string: "haimươi"
```

Lỗi nêu tiền tố `shop` và không cho khởi động. Đó là điểm mạnh so với đọc khóa lúc đang phục vụ.

Hai lỗi khác: **đọc cùng một khóa bằng `@Value` ở nhiều nơi** (đổi tên phải sửa mọi chỗ), và **để mật khẩu trong `application.yaml` trên git**. Dùng biến môi trường, ví dụ `SHOP_PASSWORD` gắn vào `shop.password`.

# Tóm tắt

- `application.yaml` cho giá trị mặc định, phần `on-profile` cho từng môi trường.
- `@ConfigurationProperties` gắn một nhóm khóa vào record.
- Dòng lệnh và biến môi trường đè file.
- Khóa sai tên bị lờ đi; giá trị sai kiểu làm hỏng khởi động.

Bài tiếp theo: `004-spring-boot-rest`, làm một API đầy đủ.
