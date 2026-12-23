title: Cấu hình với application.yaml và @ConfigurationProperties
+ https://docs.spring.io/spring-boot/reference/features/external-config.html  # thứ tự ưu tiên, application.yaml, tài liệu nhiều phần theo profile, @ConfigurationProperties, ràng buộc lỏng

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

@@code demo/resources/application.yaml

@@code demo/Main.java

@@out demo.txt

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

@@out weDo.txt

## Tự làm (You Do)

1. Giá trị mặc định bằng `@DefaultValue` (`youDo1/`).
2. Từ chối `page.size` ngoài 1–100 ngay lúc khởi động, bằng constructor gọn của record (`youDo2/`).
3. Dùng `${customer.name:khách}` trong file (`youDo3/`).

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Khóa viết sai bị bỏ qua** (`misconceptionTypo/`): file ghi `page-sizes`, record có `pageSize`.

@@code misconceptionTypo/resources/application.yaml

@@out misconceptionTypo.txt

Không lỗi nào, `int` nhận 0. Đặt `@DefaultValue` hợp lý và kiểm giá trị trong constructor.

**Sai kiểu** (`brokenType/`): `page-size: hai mươi`.

@@out brokenType.txt

Lỗi nêu tiền tố `shop` và không cho khởi động. Đó là điểm mạnh so với đọc khóa lúc đang phục vụ.

Hai lỗi khác: **đọc cùng một khóa bằng `@Value` ở nhiều nơi** (đổi tên phải sửa mọi chỗ), và **để mật khẩu trong `application.yaml` trên git**. Dùng biến môi trường, ví dụ `SHOP_PASSWORD` gắn vào `shop.password`.

# Tóm tắt

- `application.yaml` cho giá trị mặc định, phần `on-profile` cho từng môi trường.
- `@ConfigurationProperties` gắn một nhóm khóa vào record.
- Dòng lệnh và biến môi trường đè file.
- Khóa sai tên bị lờ đi; giá trị sai kiểu làm hỏng khởi động.

Bài tiếp theo: `004-spring-boot-rest`, làm một API đầy đủ.
=====QUIZ
# Quiz: cấu hình Spring Boot

Trả lời mà không mở lại bài.

1. File nào Boot tự nạp?
2. `---` và `on-profile` dùng làm gì?
3. Khóa `read-timeout` gắn vào trường nào của record?
4. File ghi `page-size: 20`, profile `prod` ghi 50, dòng lệnh ghi 5. Kết quả?
5. Cần gì để record thành bean?
6. Khóa viết sai thì chuyện gì xảy ra?
7. Muốn chặn giá trị vô lý lúc khởi động, đặt kiểm tra ở đâu?
8. Vì sao record tốt hơn nhiều `@Value` rải rác?

<details><summary>Đáp án gợi ý</summary>

1. `application.yaml` hoặc `application.properties`.
2. Tách phần cấu hình chỉ áp dụng khi profile bật.
3. `readTimeout`.
4. `5`.
5. `@EnableConfigurationProperties` (hoặc quét thuộc tính cấu hình).
6. Bị bỏ qua, trường nhận giá trị mặc định. Sai thường gặp: nghĩ sẽ báo lỗi.
7. Constructor gọn của record.
8. Một chỗ khai báo, có kiểu, kiểm được một lần.

</details>
