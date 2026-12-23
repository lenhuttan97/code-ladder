title: "Bảo mật ứng dụng: xác thực, phân quyền và ba lỗi kinh điển"
+ https://owasp.org/www-project-top-ten/
+ https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html  # PBKDF2 parameters
+ https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt xác thực với phân quyền và tìm chỗ thiếu phân quyền.
2. Lưu mật khẩu đúng cách và giải thích muối cùng số vòng lặp.
3. Chặn injection và đọc file ngoài thư mục cho phép.
4. Viết test cho các quy tắc bảo mật.

# Giải thích

Bài 040 chia ứng dụng thành các lớp. Bảo mật đi xuyên qua mọi lớp, và khác các yêu cầu khác ở một điểm: thiếu nó thì chương trình vẫn chạy đúng với người dùng tử tế.

## Hai câu hỏi

- **Xác thực** (authentication): bạn là ai? Mật khẩu, token, khóa truy cập.
- **Phân quyền** (authorization): bạn được làm gì với **thứ này**? Phải hỏi ở mỗi yêu cầu, với từng dữ liệu.

Phần lớn sự cố nằm ở câu thứ hai: người dùng đăng nhập hợp lệ, rồi đổi `/orders/1` thành `/orders/2`.

## Dữ liệu và lệnh phải tách nhau

**Injection** xảy ra khi chuỗi của người dùng được ghép vào một lệnh: SQL, shell, đường dẫn. Bên nhận không phân biệt được phần nào là lệnh, phần nào là dữ liệu. Cách chữa luôn cùng một ý: truyền dữ liệu qua đường riêng.

# Ví dụ

## Ví dụ mẫu (I Do): lưu mật khẩu

@@code Passwords.java

@@code PasswordDemo.java

@@out PasswordDemo.java

Từng quyết định:

1. Không lưu mật khẩu, chỉ lưu kết quả băm một chiều.
2. **Muối** ngẫu nhiên cho từng người. Hai người cùng mật khẩu có hai giá trị khác nhau, nên kẻ có bảng dữ liệu phải thử riêng từng người.
3. **600 000 vòng** làm mỗi lần thử tốn khoảng vài trăm mili giây. Người dùng không để ý; kẻ thử một tỷ mật khẩu thì có. Con số theo khuyến nghị của OWASP cho PBKDF2-HMAC-SHA256.
4. Số vòng nằm trong chuỗi lưu, để tăng dần về sau mà không làm hỏng mật khẩu cũ.
5. `MessageDigest.isEqual` so xong toàn bộ rồi mới trả lời, nên thời gian không tiết lộ đúng được bao nhiêu byte.

PBKDF2 được chọn vì có sẵn trong JDK. OWASP ưu tiên Argon2id; cần thư viện ngoài. Trong ứng dụng Spring, dùng `PasswordEncoder` của Spring Security thay vì tự viết.

## Phân quyền nằm cạnh dữ liệu

@@code Orders.java

@@code AccessDemo.java

@@out AccessDemo.java

`findUnsafe` đưa địa chỉ nhà của Minh cho Lan. Lan đã đăng nhập hợp lệ, không có gì bất thường trong log. `find` bắt buộc truyền `user`, nên người gọi không thể quên.

"Không có" và "không phải của bạn" cho cùng câu trả lời. Phân biệt hai trường hợp là cho người ngoài biết đơn nào tồn tại.

## Cùng làm (We Do): đường dẫn do người dùng gửi

Khách tải ảnh theo tên. Điền điều kiện để không ra khỏi thư mục:

```java
Path root = uploads.toAbsolutePath().normalize();
Path file = root.resolve(name).____;
if (!file.____(root) || file.equals(root)) {
    throw new IllegalArgumentException("not inside the upload folder");
}
```

Gợi ý: `../` phải được rút gọn **trước** khi kiểm tra.

@@code PathDemo.java

@@out PathDemo.java

Đáp án: `normalize()` và `startsWith`. `Path.startsWith` so theo từng thành phần, nên `/srv/uploads-old` không bị nhầm là nằm trong `/srv/uploads`; so bằng `String.startsWith` thì nhầm. Nếu trong thư mục có thể có liên kết tượng trưng, kiểm tra thêm bằng `toRealPath()`. Cách an toàn hơn nữa: tự đặt tên file, chỉ lưu tên gốc trong cơ sở dữ liệu.

## Injection nhìn từ bên trong

@@code InjectionDemo.java

@@out InjectionDemo.java

Dòng đầu: điều kiện `OR '1'='1'` trở thành một phần của câu lệnh và trả về mọi người dùng. Sửa bằng `PreparedStatement`: `WHERE name = ?` rồi `setString(1, name)`. Dòng hai: shell chạy cả `rm`. Dòng ba: `ProcessBuilder` với danh sách tham số không qua shell, nên dấu chấm phẩy chỉ là một ký tự trong tên file.

## Tự làm (You Do)

1. Đổi `Passwords.ITERATIONS` thành 700 000. Mật khẩu lưu trước đó có còn đăng nhập được không? Viết `needsUpgrade(stored)` để nâng cấp khi người dùng đăng nhập.
2. Thêm quy tắc: nhân viên hỗ trợ xem được đơn nhưng không thấy địa chỉ. Đặt quy tắc ở đâu? Viết test trước.
3. Với một API của bạn, liệt kê các endpoint có `{id}`. Endpoint nào kiểm tra chủ sở hữu, endpoint nào chỉ kiểm tra đăng nhập?

Gợi ý bài 1: vẫn đăng nhập được, vì số vòng cũ nằm trong chuỗi lưu.

# Lỗi hay gặp

## 1. Băm mật khẩu bằng SHA-256 một lần

SHA-256 được thiết kế để **nhanh**. Card đồ họa thử hàng tỷ lần mỗi giây. Sửa: hàm chậm có muối như Argon2id, bcrypt, PBKDF2.

## 2. Ẩn nút trên giao diện thay cho phân quyền

Người dùng gọi thẳng API bằng `curl`. Sửa: kiểm tra ở máy chủ; ẩn nút chỉ để giao diện gọn.

## 3. Lọc ký tự nguy hiểm thay cho tách dữ liệu

Danh sách cấm luôn thiếu một trường hợp, và tên `O'Brien` thì bị chặn oan. Sửa: tham số hóa.

## 4. Ghi bí mật vào log hoặc vào Git

`log.info("login {}", request)` in cả mật khẩu. Khóa API đã commit thì coi như lộ, kể cả khi xóa ở commit sau. Sửa: không log cả đối tượng yêu cầu; thu hồi khóa ngay, đọc từ biến môi trường hoặc kho bí mật.

## 5. Không cập nhật thư viện

Lỗ hổng trong thư viện cũng là lỗ hổng của bạn. Sửa: bật công cụ quét phụ thuộc trong CI và có lịch nâng cấp.

# Tóm tắt

- Xác thực hỏi bạn là ai; phân quyền hỏi bạn được làm gì với đúng dữ liệu này.
- Mật khẩu: hàm chậm, muối riêng, lưu cả tham số.
- Đặt phân quyền cạnh dữ liệu và bắt buộc truyền người dùng vào.
- Tách dữ liệu khỏi lệnh; rút gọn đường dẫn rồi mới kiểm tra.
- Quy tắc bảo mật cũng cần test, nhất là các trường hợp bị từ chối.

Bài tiếp theo: `060-architecture-tradeoffs`, chia hệ thống thành mấy phần.
=====QUIZ
# Quiz: Bảo mật ứng dụng

Trả lời mà không mở lại bài.

1. Lan đăng nhập đúng và xem được đơn của Minh. Đây là lỗi xác thực hay phân quyền?
2. Muối dùng để làm gì? Muối có cần giữ bí mật không?
3. Vì sao SHA-256 không hợp để lưu mật khẩu, dù rất an toàn cho việc khác?
4. Vì sao nên lưu số vòng lặp cùng với giá trị băm?
5. API trả 403 cho đơn của người khác và 404 cho đơn không tồn tại. Thông tin nào bị lộ?
6. `root.resolve(name)` rồi kiểm tra `startsWith(root)` mà quên `normalize()`. Tên file nào lọt qua?
7. Sửa: `stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'")`.
8. Khóa API lỡ commit lên Git, bạn xóa ở commit tiếp theo. Còn phải làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Phân quyền.
2. Làm cho hai mật khẩu giống nhau có giá trị băm khác nhau, nên không tính sẵn được bảng tra. Không cần giữ bí mật.
3. Nó quá nhanh, kẻ tấn công thử được hàng tỷ mật khẩu mỗi giây.
4. Để tăng số vòng về sau mà vẫn kiểm tra được mật khẩu cũ.
5. Đơn nào có tồn tại. Trả cùng một câu cho cả hai.
6. `../../etc/passwd`: chuỗi vẫn bắt đầu bằng thư mục gốc cho tới khi được rút gọn.
7. `PreparedStatement` với `WHERE name = ?` và `setString(1, name)`.
8. Thu hồi khóa và tạo khóa mới ngay; khóa vẫn nằm trong lịch sử và các bản clone.

</details>
