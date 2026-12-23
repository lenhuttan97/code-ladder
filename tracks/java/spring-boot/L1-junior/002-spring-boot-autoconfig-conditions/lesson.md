---
title: "Đọc báo cáo điều kiện của auto-configuration"
track: java/spring-boot
level: L1
prereqs:
  - tracks/java/spring-boot/L1-junior/001-spring-boot-starters
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-boot/
  - https://docs.spring.io/spring-boot/reference/using/auto-configuration.html  # công tắc --debug in báo cáo điều kiện, exclude
  - https://docs.spring.io/spring-boot/reference/features/developing-auto-configuration.html  # @AutoConfiguration, file AutoConfiguration.imports, các annotation điều kiện, thứ tự của @ConditionalOnMissingBean
video:
  youtube: null
  tiktok: null
---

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

`demo/lib/GreetingAutoConfiguration.java`:

```java
package demo.lib;

import org.springframework.boot.autoconfigure.AutoConfiguration;
import org.springframework.boot.autoconfigure.condition.ConditionalOnClass;
import org.springframework.boot.autoconfigure.condition.ConditionalOnMissingBean;
import org.springframework.context.annotation.Bean;

@AutoConfiguration
@ConditionalOnClass(name = "java.time.Clock")
public class GreetingAutoConfiguration {
    @Bean
    @ConditionalOnMissingBean
    Greeter greeter() {
        return new Greeter("Xin chào");
    }
}
```

`demo/lib/SmsAutoConfiguration.java`:

```java
package demo.lib;

import org.springframework.boot.autoconfigure.AutoConfiguration;
import org.springframework.boot.autoconfigure.condition.ConditionalOnClass;

@AutoConfiguration
@ConditionalOnClass(name = "com.example.sms.SmsClient")
public class SmsAutoConfiguration {}
```

`demo/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports`:

```text
demo.lib.GreetingAutoConfiguration
demo.lib.SmsAutoConfiguration
```

`demo/lib/Greeter.java`:

```java
package demo.lib;

public record Greeter(String word) {}
```

Ứng dụng nằm ở package khác, nên hai auto-configuration trên vào được nhờ file `imports`, không nhờ quét:

`demo/app/Application.java`:

```java
package demo.app;

import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class Application {}
```

`demo/Main.java`:

```java
// Run with: java -Dserver.port=0
package demo;

import demo.app.Application;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.condition.ConditionEvaluationReport;
import org.springframework.context.ConfigurableApplicationContext;

public class Main {
    static void show(ConfigurableApplicationContext context, String autoConfiguration) {
        var report = ConditionEvaluationReport.get(context.getBeanFactory());
        report.getConditionAndOutcomesBySource().forEach((source, outcomes) -> {
            if (source.endsWith("." + autoConfiguration)) {
                System.out.println(autoConfiguration + ": khớp = " + outcomes.isFullMatch());
                outcomes.forEach(o -> {
                    if (!o.getOutcome().isMatch()) {
                        System.out.println("  không khớp: " + o.getOutcome().getMessage());
                    }
                });
            }
        });
    }

    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, args)) {
            show(context, "DispatcherServletAutoConfiguration");
            show(context, "GreetingAutoConfiguration");
            show(context, "SmsAutoConfiguration");
        }
    }
}
```

```
DispatcherServletAutoConfiguration: khớp = true
GreetingAutoConfiguration: khớp = true
SmsAutoConfiguration: khớp = false
  không khớp: @ConditionalOnClass did not find required class 'com.example.sms.SmsClient'
```

Đọc từ dưới lên khi tìm lỗi: `SmsAutoConfiguration` bị loại vì thiếu lớp `com.example.sms.SmsClient`. Thêm thư viện chứa lớp đó là nó tự bật.

## Cùng làm (We Do): bật tính năng bằng cấu hình

```java
@Bean
@ConditionalOnProperty(name = "____", havingValue = "____")
Banner banner() { ... }
```

Cần: chạy `--shop.banner=true` thì có `Banner`. Đáp án: `shop.banner`, `true`.

```
shop.banner=true -> có Banner: true
shop.banner=false -> có Banner: false
```

## Tự làm (You Do)

1. Khai `JsonMapper` của riêng bạn và kiểm tra bean mặc định còn không (`youDo1/`).
2. Thanh toán tiền mặt chỉ khi chưa có cách thanh toán khác (`youDo2/`).
3. Đếm trong báo cáo: có nguồn khớp và nguồn không khớp (`youDo3/`).

```
myMapper: true
jacksonJsonMapper: false
```

```
thanh toán: thẻ
```

```
có điều kiện khớp: true
có điều kiện không khớp: true
```

# Lỗi hay gặp

**Điều kiện sai làm mất bean người khác cần** (`brokenMissingBean/Main.java`): `Mailer` chỉ có khi đặt `shop.mail.host`, còn `signup` luôn cần nó.

```
NoSuchBeanDefinitionException
No qualifying bean of type 'brokenMissingBean.Mailer' available
```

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
