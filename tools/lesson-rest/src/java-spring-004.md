title: Profiles, Environment và thuộc tính
+ https://docs.spring.io/spring-framework/reference/core/beans.html  # mục lục phần IoC container
+ https://docs.spring.io/spring-framework/reference/core/beans/environment.html  # @Profile, profile mặc định, spring.profiles.active, PropertySource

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

@@code demo/app.properties

@@code demo/Main.java

Dòng đầu `// Run with:` cho `run.sh` biết thêm `-Dspring.profiles.active=prod -Dshop.page-size=50`.

@@out demo.txt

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

@@out weDo.txt

## Tự làm (You Do)

1. Một bean chỉ có mặt khi **không** đặt profile nào (`youDo1/`).
2. Thêm một `MapPropertySource` chứa giá trị mặc định ở cuối danh sách, chạy với `-Dshop.retries=5` (`youDo2/`).
3. Viết hàm trả danh sách khóa bắt buộc còn thiếu, để báo một lần thay vì lỗi từng cái (`youDo3/`).

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Quên bật profile** (`brokenNoProfile/Main.java`): `ConsoleMailer` chỉ có ở `dev`, chạy không đặt gì.

@@out brokenNoProfile.txt

Lỗi giống thiếu bean ở bài 001. Khi gặp nó, in `env.getActiveProfiles()` trước.

**Thiếu khóa bắt buộc** (`brokenProperty/Main.java`):

@@out brokenProperty.txt

**Bật profile quá muộn** (`misconceptionLate/Main.java`): đặt profile sau khi context đã khởi động.

@@out misconceptionLate.txt

Không có lỗi, bean đơn giản là không có.

Một lỗi nữa: **để mật khẩu trong file `app.properties` rồi commit.** Bí mật đưa vào bằng biến môi trường hoặc kho bí mật của nơi triển khai.

# Tóm tắt

- `@Profile` chọn bean theo môi trường; bật trước khi `refresh`.
- `Environment` tra khóa từ nhiều nguồn, theo thứ tự ưu tiên.
- `-D` và biến môi trường đè file.
- `getRequiredProperty` để hỏng sớm.

Bài tiếp theo: `005-spring-events`, các bean nói chuyện mà không biết nhau.
=====QUIZ
# Quiz: profile và thuộc tính

Trả lời mà không mở lại bài.

1. `@Profile("!test")` nghĩa là gì?
2. Hai cách bật profile.
3. Không bật profile nào thì profile nào có hiệu lực?
4. File ghi `port=80`, chạy với `-Dport=90`. `env.getProperty("port")`?
5. `getProperty` và `getRequiredProperty` khác gì?
6. `setActiveProfiles` gọi sau khi context đã chạy. Kết quả?
7. Một bean biến mất trên máy thật. Kiểm gì đầu tiên?
8. Mật khẩu database nên đặt ở đâu?

<details><summary>Đáp án gợi ý</summary>

1. Bean tồn tại khi `test` không bật.
2. `-Dspring.profiles.active=...`, `setActiveProfiles` trước `refresh`.
3. `default`.
4. `90`.
5. Cái sau ném lỗi khi thiếu.
6. Không có tác dụng lên bean đã tạo. Sai thường gặp: nghĩ bean được tạo lại.
7. Profile đang bật.
8. Biến môi trường hoặc kho bí mật, không nằm trong repo.

</details>
