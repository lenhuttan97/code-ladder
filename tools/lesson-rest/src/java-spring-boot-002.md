title: Đọc báo cáo điều kiện của auto-configuration
+ https://docs.spring.io/spring-boot/reference/using/auto-configuration.html  # công tắc --debug in báo cáo điều kiện, exclude
+ https://docs.spring.io/spring-boot/reference/features/developing-auto-configuration.html  # @AutoConfiguration, file AutoConfiguration.imports, các annotation điều kiện, thứ tự của @ConditionalOnMissingBean

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc `@ConditionalOnClass`, `@ConditionalOnMissingBean`, `@ConditionalOnProperty`.
2. Dùng báo cáo điều kiện để trả lời "vì sao bean này có hoặc không".
3. Viết một auto-configuration nhỏ.
4. Đè bean mặc định bằng bean của mình.

# Giải thích

Bài 001 nói auto-configuration chỉ chạy khi đủ điều kiện. Khi một bean thiếu hay một bean lạ xuất hiện, bạn cần đọc được điều kiện.

## 1. Ba điều kiện gặp nhiều nhất

| Annotation | Đúng khi |
|---|---|
| `@ConditionalOnClass` | lớp đó có trên classpath |
| `@ConditionalOnMissingBean` | chưa có bean kiểu đó |
| `@ConditionalOnProperty` | khóa cấu hình có giá trị phù hợp |

`@ConditionalOnMissingBean` là cách Boot **lùi lại**: bạn khai `JsonMapper` của mình thì bản mặc định không được tạo.

## 2. Báo cáo điều kiện

Chạy ứng dụng với `--debug` (hoặc `-Ddebug`), Boot in mục **CONDITIONS EVALUATION REPORT**: phần *Positive matches* (đã áp dụng) và *Negative matches* (bị loại, kèm lý do). Trong code, cùng dữ liệu đó nằm ở `ConditionEvaluationReport`.

## 3. Một auto-configuration tự viết

Lớp gắn `@AutoConfiguration`, được liệt kê trong file
`META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports`. Nó được xử lý **sau** cấu hình của người dùng, nên `@ConditionalOnMissingBean` nhìn thấy bean của bạn. Tài liệu khuyên chỉ dùng điều kiện này trong auto-configuration, vì ở cấu hình thường kết quả phụ thuộc thứ tự khai báo.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): ba auto-configuration, ba số phận

@@code demo/lib/GreetingAutoConfiguration.java

@@code demo/lib/SmsAutoConfiguration.java

@@code demo/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports

@@code demo/lib/Greeter.java

Ứng dụng nằm ở package khác, nên hai auto-configuration trên vào được nhờ file `imports`, không nhờ quét:

@@code demo/app/Application.java

@@code demo/Main.java

@@out demo.txt

Đọc từ dưới lên khi tìm lỗi: `SmsAutoConfiguration` bị loại vì thiếu lớp `com.example.sms.SmsClient`. Thêm thư viện chứa lớp đó là nó tự bật.

## Cùng làm (We Do): bật tính năng bằng cấu hình

```java
@Bean
@ConditionalOnProperty(name = "____", havingValue = "____")
Banner banner() { ... }
```

Cần: chạy `--shop.banner=true` thì có `Banner`. Đáp án: `shop.banner`, `true`.

@@out weDo.txt

## Tự làm (You Do)

1. Khai `JsonMapper` của riêng bạn và kiểm tra bean mặc định còn không (`youDo1/`).
2. Thanh toán tiền mặt chỉ khi chưa có cách thanh toán khác (`youDo2/`).
3. Đếm trong báo cáo: có nguồn khớp và nguồn không khớp (`youDo3/`).

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Điều kiện sai làm mất bean người khác cần** (`brokenMissingBean/Main.java`): `Mailer` chỉ có khi đặt `shop.mail.host`, còn `signup` luôn cần nó.

@@out brokenMissingBean.txt

Báo cáo điều kiện sẽ ghi rõ khóa nào thiếu. Hoặc cho `signup` cùng điều kiện, hoặc cung cấp một `Mailer` mặc định.

Ba hiểu sai:

- **"Boot tạo bean mặc định rồi mình ghi đè sau".** Bean mặc định không hề được tạo khi bạn đã có bean cùng kiểu.
- **Dùng `@ConditionalOnMissingBean` trong cấu hình thường** rồi đổi thứ tự khai báo làm kết quả đổi.
- **Để `--debug` bật trên máy chạy thật.** Log rất dài; bật khi chẩn đoán rồi tắt.

# Tóm tắt

- Mỗi auto-configuration có điều kiện; không đủ thì bỏ qua.
- `--debug` in lý do khớp và không khớp.
- Boot lùi lại khi bạn đã khai bean.
- Auto-configuration riêng cần `@AutoConfiguration` và file `imports`.

Bài tiếp theo: `003-spring-boot-config`, đưa cấu hình vào đối tượng có kiểu.
=====QUIZ
# Quiz: điều kiện auto-configuration

Trả lời mà không mở lại bài.

1. Muốn biết vì sao một bean không được tạo, chạy ứng dụng thế nào?
2. `@ConditionalOnClass` kiểm cái gì?
3. Bạn khai `JsonMapper` của mình. Bản mặc định ra sao?
4. Auto-configuration được tìm bằng cách nào?
5. Vì sao auto-configuration chạy sau cấu hình người dùng lại quan trọng?
6. `@ConditionalOnProperty(name="a.b", havingValue="true")`, không đặt gì. Bean có không?
7. Lỗi thiếu bean sau khi thêm điều kiện. Hai cách sửa?
8. Vì sao không nên dựa vào `@ConditionalOnMissingBean` trong `@Configuration` thường?

<details><summary>Đáp án gợi ý</summary>

1. Thêm `--debug` và đọc Negative matches.
2. Lớp có trên classpath không.
3. Không được tạo. Sai thường gặp: cả hai cùng tồn tại.
4. File `AutoConfiguration.imports`.
5. Để nó thấy bean của người dùng và lùi lại.
6. Không.
7. Đặt cùng điều kiện cho bên dùng, hoặc cung cấp mặc định.
8. Kết quả phụ thuộc thứ tự định nghĩa bean.

</details>
