title: Starters và auto-configuration
+ https://docs.spring.io/spring-boot/reference/using/build-systems.html  # danh sách starter, spring-boot-starter-webmvc (Spring Boot 4.2)
+ https://docs.spring.io/spring-boot/reference/using/auto-configuration.html  # @SpringBootApplication, --debug, loại bớt auto-configuration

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

@@code demo/Main.java

@@out demo.txt

Không bean nào trong ba cái trên do ta khai. Một `@RestController` trả `String` là đủ để có endpoint.

## Cùng làm (We Do): không cần web

Ứng dụng chạy một lần rồi thoát thì không cần Tomcat. Điền:

```java
var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.____);
try (var context = builder.run(args)) { ... }
```

Gợi ý: có ba loại, servlet, reactive và không.

Đáp án: `NONE`.

@@out weDo.txt

Jackson vẫn có vì nó không phụ thuộc web server.

## Tự làm (You Do)

1. Thêm `ApplicationRunner` in một dòng khi ứng dụng sẵn sàng, đọc đối số `--shop` (`youDo1/`).
2. Loại `JacksonAutoConfiguration` bằng `exclude` và kiểm tra bean nào mất (`youDo2/`).
3. Viết endpoint `/health` trả JSON, gọi thêm một đường dẫn không tồn tại (`youDo3/`).

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Lớp nằm ngoài package được quét** (`misconceptionScan/`): hai lớp ở hai package anh em.

@@code misconceptionScan/app/Application.java

@@code misconceptionScan/other/HiddenService.java

@@out misconceptionScan.txt

Không có lỗi nào lúc khởi động, bean chỉ đơn giản là không có. Đặt lớp `@SpringBootApplication` ở **package gốc** của dự án.

**Cấu hình sai kiểu** (`brokenPort/Main.java`, chạy với `-Dserver.port=tam-muoi`):

@@out brokenPort.txt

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
=====QUIZ
# Quiz: starters và auto-configuration

Trả lời mà không mở lại bài.

1. Starter là gì?
2. Vì sao phụ thuộc trong `pom.xml` không cần ghi version?
3. `@SpringBootApplication` gồm ba việc gì?
4. Starter web cho Spring Boot 4 tên gì?
5. Một `@Service` không được tạo mà không có lỗi. Kiểm gì trước?
6. Cách chạy ứng dụng không mở cổng nào?
7. `server.port=0` nghĩa là gì?
8. Vì sao đừng thêm starter "để sẵn"?

<details><summary>Đáp án gợi ý</summary>

1. Phụ thuộc gom sẵn bộ thư viện cho một việc.
2. Parent quản phiên bản.
3. Cấu hình, quét thành phần, bật auto-configuration.
4. `spring-boot-starter-webmvc`. Câu cũ hay gặp: `starter-web`.
5. Nó có nằm dưới package của lớp chính không, có annotation không.
6. `WebApplicationType.NONE`.
7. Chọn một cổng trống bất kỳ.
8. Kéo thêm auto-configuration và yêu cầu cấu hình không cần.

</details>
