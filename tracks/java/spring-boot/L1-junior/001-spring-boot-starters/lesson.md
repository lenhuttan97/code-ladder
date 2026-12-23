---
title: "Starters và auto-configuration"
track: java/spring-boot
level: L1
prereqs:
  - tracks/java/spring/L1-junior/001-spring-context
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-boot/
  - https://docs.spring.io/spring-boot/reference/using/build-systems.html  # danh sách starter, spring-boot-starter-webmvc (Spring Boot 4.2)
  - https://docs.spring.io/spring-boot/reference/using/auto-configuration.html  # @SpringBootApplication, --debug, loại bớt auto-configuration
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo starter và viết lớp `@SpringBootApplication`.
2. Giải thích auto-configuration tạo ra những gì và vì sao.
3. Tắt một auto-configuration hoặc chạy không có web server.
4. Tránh bẫy package khi quét thành phần.

# Giải thích

`java/spring` cho bạn tự khai từng bean. Một ứng dụng web cần server, bộ định tuyến, bộ đổi JSON: hàng chục bean giống nhau giữa mọi dự án. **Spring Boot** làm sẵn phần đó.

## 1. Starter

**Starter** là một phụ thuộc gom đúng bộ thư viện cho một việc. `spring-boot-starter-webmvc` kéo theo Spring MVC, Tomcat nhúng và Jackson. Phiên bản do `spring-boot-starter-parent` quản, nên bạn không ghi version cho từng thư viện.

```xml
<parent>
  <groupId>org.springframework.boot</groupId>
  <artifactId>spring-boot-starter-parent</artifactId>
  <version>4.2.1</version>
</parent>
<dependency>
  <groupId>org.springframework.boot</groupId>
  <artifactId>spring-boot-starter-webmvc</artifactId>
</dependency>
```

Nhiều hướng dẫn cũ ghi `spring-boot-starter-web`; tài liệu hiện nay coi tên đó là cũ.

## 2. `@SpringBootApplication` và `SpringApplication.run`

`@SpringBootApplication` gộp ba thứ: đây là lớp cấu hình, quét thành phần từ package của nó, và **bật auto-configuration**. `SpringApplication.run` tạo context, khởi động server, trả về context.

## 3. Auto-configuration

**Auto-configuration** là các lớp cấu hình viết sẵn, mỗi lớp chỉ có hiệu lực khi đủ điều kiện: có lớp nào trên classpath, người dùng đã khai bean đó chưa. Có Spring MVC thì có `dispatcherServlet`; có Jackson thì có một `JsonMapper`. Bài 002 đọc các điều kiện đó.

# Ví dụ

Chạy `bash code/run.sh`. Script biên dịch từng thư mục với Spring Boot 4.2.1 (khai trong `pom.xml`), tắt banner và log để output gọn, và server chọn cổng trống (`server.port=0`). `Http.java` là vài dòng gọi chính ứng dụng rồi in mã trạng thái.

## Ví dụ mẫu (I Do): một API trong vài dòng

`demo/Main.java`:

```java
// Run with: java -Dserver.port=0
package demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
class HelloController {
    @GetMapping("/hello")
    String hello() {
        return "xin chào";
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            for (String bean : new String[] {"dispatcherServlet", "jacksonJsonMapper", "tomcatServletWebServerFactory"}) {
                System.out.println(bean + ": " + context.containsBean(bean));
            }
            Http.call(context, "GET", "/hello");
        }
    }
}
```

```
dispatcherServlet: true
jacksonJsonMapper: true
tomcatServletWebServerFactory: true
GET /hello -> 200 xin chào
```

Không bean nào trong ba cái trên do ta khai. Một `@RestController` trả `String` là đủ để có endpoint.

## Cùng làm (We Do): không cần web

Ứng dụng chạy một lần rồi thoát thì không cần Tomcat. Điền:

```java
var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.____);
try (var context = builder.run(args)) { ... }
```

Gợi ý: có ba loại, servlet, reactive và không.

Đáp án: `NONE`.

```
có dispatcherServlet: false
có jacksonJsonMapper: true
```

Jackson vẫn có vì nó không phụ thuộc web server.

## Tự làm (You Do)

1. Thêm `ApplicationRunner` in một dòng khi ứng dụng sẵn sàng, đọc đối số `--shop` (`youDo1/`).
2. Loại `JacksonAutoConfiguration` bằng `exclude` và kiểm tra bean nào mất (`youDo2/`).
3. Viết endpoint `/health` trả JSON, gọi thêm một đường dẫn không tồn tại (`youDo3/`).

```
ứng dụng đã sẵn sàng, đối số: [code-ladder]
```

```
jacksonJsonMapper còn không: false
dispatcherServlet còn không: true
```

```
GET /health -> 200 {"status":"ok"}
GET /missing -> 404
```

# Lỗi hay gặp

**Lớp nằm ngoài package được quét** (`misconceptionScan/`): hai lớp ở hai package anh em.

`misconceptionScan/app/Application.java`:

```java
package misconceptionScan.app;

import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class Application {}
```

`misconceptionScan/other/HiddenService.java`:

```java
package misconceptionScan.other;

import org.springframework.stereotype.Service;

@Service
public class HiddenService {}
```

```
có bean hiddenService: false
```

Không có lỗi nào lúc khởi động, bean chỉ đơn giản là không có. Đặt lớp `@SpringBootApplication` ở **package gốc** của dự án.

**Cấu hình sai kiểu** (`brokenPort/Main.java`, chạy với `-Dserver.port=tam-muoi`):

```
NumberFormatException: For input string: "tam-muoi"
```

Hai lỗi khác:

- **Tự ghi version cho thư viện mà parent đã quản**: dễ lệch nhau, lỗi lúc chạy.
- **Thêm starter mà không cần**: mỗi starter kéo theo auto-configuration, và ứng dụng có thể đòi cấu hình (ví dụ database) mà bạn không dùng.

# Tóm tắt

- Starter gom thư viện, parent quản phiên bản.
- `@SpringBootApplication` = cấu hình + quét + auto-configuration.
- Auto-configuration chỉ tạo bean khi đủ điều kiện.
- `exclude` để tắt, `WebApplicationType.NONE` khi không cần web.
- Lớp chính đặt ở package gốc.

Bài tiếp theo: `002-spring-boot-autoconfig-conditions`, vì sao một bean có hoặc không.
