title: "Mini-project: dịch vụ cấu hình"
+ https://docs.spring.io/spring-framework/reference/core/beans.html  # IoC container
+ https://docs.spring.io/spring-framework/reference/core/beans/environment.html  # Environment, profile
+ https://docs.spring.io/spring-framework/reference/core/beans/context-introduction.html  # sự kiện ứng dụng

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

@@code demo/ConfigSource.java

Hai nguồn mặc định, mỗi profile một cái, và nguồn đọc `Environment`:

@@code demo/DefaultSources.java

@@code demo/EnvironmentSource.java

Dịch vụ: duyệt nguồn, lấy giá trị đầu tiên có.

@@code demo/ConfigService.java

Ba quyết định: `require` và `getInt` báo lỗi có tên khóa; `set` chỉ phát sự kiện khi giá trị thật sự đổi; bảng `overrides` dùng `ConcurrentHashMap` vì service là singleton, nhiều luồng dùng chung.

Sự kiện và người nghe:

@@code demo/ConfigChanged.java

@@code demo/AuditListener.java

Cấu hình chỉ có việc quét package:

@@code demo/AppConfig.java

Chạy cả hai môi trường:

@@code demo/Main.java

@@out demo.txt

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

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Tưởng thiếu bean thì danh sách tiêm sẽ làm hỏng khởi động** (`misconceptionNoSource/Main.java`):

@@out misconceptionNoSource.txt

Danh sách rỗng vẫn hợp lệ khi tiêm qua constructor; trường gắn `@Autowired` thì ngược lại, thiếu bean là `UnsatisfiedDependencyException`. Nếu quên `@Component` trên mọi nguồn, lỗi chỉ lộ khi có người xin khóa. Nếu cần ít nhất một, kiểm trong constructor.

**Tưởng thứ tự đăng ký quyết định thứ tự trong danh sách** (`misconceptionOrder/Main.java`):

@@out misconceptionOrder.txt

`@Order` quyết định, hãy ghi nó thay vì dựa vào may rủi.

**Giá trị không đổi được kiểu** (`brokenBadNumber/Main.java`): `shop.page-size` là chữ.

@@out brokenBadNumber.txt

Đọc và đổi kiểu mọi khóa quan trọng ngay lúc khởi động, để lỗi hiện ra khi triển khai, không phải lúc khách bấm nút.

Hai lỗi nữa: ghi giá trị bí mật vào nhật ký thay đổi (`AuditListener` cần dùng cách che ở You Do 1), và quên rằng `set` chỉ sống trong bộ nhớ: khởi động lại là mất.

# Tóm tắt

- `List<Interface>` nhận mọi bản cài đặt, sắp theo `@Order`.
- Profile chọn bộ mặc định, `Environment` đè lên, `set` đè trên cùng.
- Phát sự kiện khi giá trị đổi để tách phần ghi nhật ký.
- Kiểm kiểu sớm, che bí mật.

Bài tiếp theo: `007-spring-aop`, thêm hành vi quanh phương thức.
=====QUIZ
# Quiz: dịch vụ cấu hình

Trả lời mà không mở lại bài.

1. Tham số `List<ConfigSource>` nhận những gì?
2. Cái gì quyết định thứ tự trong danh sách?
3. Muốn thêm nguồn đọc file, sửa lớp nào?
4. `set` cùng giá trị hai lần phát mấy sự kiện? Vì sao nên vậy?
5. Vì sao dùng `ConcurrentHashMap`?
6. Không có nguồn nào được đăng ký. Context có khởi động không?
7. Khóa `page-size` là chữ. Nên phát hiện lúc nào?
8. Nhật ký thay đổi của `db.password` cần gì?

<details><summary>Đáp án gợi ý</summary>

1. Mọi bean implement `ConfigSource`.
2. `@Order`. Sai thường gặp: thứ tự đăng ký.
3. Không sửa; thêm một lớp mới.
4. Một; không đổi thì không có gì để báo.
5. Singleton bị nhiều luồng dùng chung.
6. Có, danh sách rỗng. Sai thường gặp: không.
7. Lúc khởi động.
8. Che giá trị.

</details>
