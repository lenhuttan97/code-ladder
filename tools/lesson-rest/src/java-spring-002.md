title: "Kiểu định nghĩa bean: quét thành phần và @Bean"
+ https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html  # @Component, @Service, @Repository, @ComponentScan, bộ lọc
+ https://docs.spring.io/spring-framework/reference/core/beans/java/configuration-annotation.html  # @Configuration, @Bean gọi lẫn nhau, proxyBeanMethods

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

@@code demo/Main.java

@@out demo.txt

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

@@out weDo.txt

## Tự làm (You Do)

1. Đặt tên bean bằng `@Component("vat")` rồi kiểm tra `containsBean` với ba tên (`youDo1/`).
2. Phương thức `@Bean` `retryPolicy` nhận `Duration` từ một `@Bean` khác qua tham số (`youDo2/`).
3. Cấu hình cho test: quét như thường nhưng loại `RealSender` và đăng ký bản giả (`youDo3/`).

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Lớp không được quét** (`brokenNotScanned/Main.java`): `OrderRepository` quên `@Repository`.

@@out brokenNotScanned.txt

Ba nguyên nhân cần kiểm theo thứ tự: lớp có annotation chưa, có nằm dưới package được quét không, có bị profile loại không (bài 004).

**`@Bean` trong `@Component`** (`misconceptionLite/Main.java`): hai lớp cấu hình giống nhau, chỉ khác annotation, và `holder()` gọi `pool()`.

@@out misconceptionLite.txt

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
=====QUIZ
# Quiz: định nghĩa bean

Trả lời mà không mở lại bài.

1. `@ComponentScan` quét những package nào?
2. `@Service` khác `@Component` ở đâu?
3. Tên bean mặc định của lớp `PriceRule`? Của phương thức `@Bean Clock systemClock()`?
4. Bạn cần một bean cho lớp trong thư viện. Làm thế nào?
5. Lỗi thiếu bean dù lớp nằm trong dự án. Kể ba thứ cần kiểm.
6. Trong `@Component`, `@Bean a()` được gọi từ `@Bean b()`. Có mấy đối tượng `a`?
7. Sửa câu 6 bằng hai cách.
8. Vì sao đồng hồ nên là bean?

<details><summary>Đáp án gợi ý</summary>

1. Package của lớp mang annotation và các package con.
2. Cùng được quét; `@Service` nói rõ vai trò.
3. `priceRule`, `systemClock`.
4. Phương thức `@Bean` trong lớp `@Configuration`.
5. Annotation, vị trí package, profile.
6. Hai: một do container quản lý, một do lời gọi Java. Sai thường gặp: một.
7. Đổi sang `@Configuration`, hoặc nhận `a` qua tham số của `b`.
8. Để test đưa đồng hồ cố định vào, output lặp lại được.

</details>
