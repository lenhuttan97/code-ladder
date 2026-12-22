---
title: ""Bảo mật ứng dụng: xác thực, phân quyền và ba lỗi kinh điển""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L3-senior/040-layering-and-dto
status: verified
scene3d: null
sources:
  - https://www.baeldung.com/spring-security
  - https://owasp.org/www-project-top-ten/
  - https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html  # PBKDF2 parameters
  - https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html
video:
  youtube: null
  tiktok: null
---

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

`Passwords.java`:

```java
import java.security.GeneralSecurityException;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.util.Base64;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

/** Stores "iterations:salt:hash", never the password. */
final class Passwords {
    static final int ITERATIONS = 600_000;
    private static final SecureRandom RANDOM = new SecureRandom();

    private Passwords() {}

    static String hash(char[] password) {
        byte[] salt = new byte[16];
        RANDOM.nextBytes(salt);
        Base64.Encoder encoder = Base64.getEncoder();
        return ITERATIONS + ":" + encoder.encodeToString(salt) + ":"
                + encoder.encodeToString(derive(password, salt, ITERATIONS));
    }

    static boolean matches(char[] password, String stored) {
        String[] parts = stored.split(":");
        Base64.Decoder decoder = Base64.getDecoder();
        byte[] actual = derive(password, decoder.decode(parts[1]), Integer.parseInt(parts[0]));
        return MessageDigest.isEqual(actual, decoder.decode(parts[2]));
    }

    private static byte[] derive(char[] password, byte[] salt, int iterations) {
        PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, 256);
        try {
            return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).getEncoded();
        } catch (GeneralSecurityException error) {
            throw new IllegalStateException("PBKDF2 is not available", error);
        } finally {
            spec.clearPassword();
        }
    }
}
```

`PasswordDemo.java`:

```java
public class PasswordDemo {
    public static void main(String[] args) {
        String lan = Passwords.hash("tea-and-milk".toCharArray());
        String minh = Passwords.hash("tea-and-milk".toCharArray());
        System.out.println("starts with " + lan.substring(0, 7));
        System.out.println("same password, same hash: " + lan.equals(minh));
        System.out.println("right password: " + Passwords.matches("tea-and-milk".toCharArray(), lan));
        System.out.println("wrong password: " + Passwords.matches("tea".toCharArray(), lan));
    }
}
```

```
starts with 600000:
same password, same hash: false
right password: true
wrong password: false
```

Từng quyết định:

1. Không lưu mật khẩu, chỉ lưu kết quả băm một chiều.
2. **Muối** ngẫu nhiên cho từng người. Hai người cùng mật khẩu có hai giá trị khác nhau, nên kẻ có bảng dữ liệu phải thử riêng từng người.
3. **600 000 vòng** làm mỗi lần thử tốn khoảng vài trăm mili giây. Người dùng không để ý; kẻ thử một tỷ mật khẩu thì có. Con số theo khuyến nghị của OWASP cho PBKDF2-HMAC-SHA256.
4. Số vòng nằm trong chuỗi lưu, để tăng dần về sau mà không làm hỏng mật khẩu cũ.
5. `MessageDigest.isEqual` so xong toàn bộ rồi mới trả lời, nên thời gian không tiết lộ đúng được bao nhiêu byte.

PBKDF2 được chọn vì có sẵn trong JDK. OWASP ưu tiên Argon2id; cần thư viện ngoài. Trong ứng dụng Spring, dùng `PasswordEncoder` của Spring Security thay vì tự viết.

## Phân quyền nằm cạnh dữ liệu

`Orders.java`:

```java
import java.util.Map;
import java.util.Optional;

/** Authorization lives next to the data, so no caller can forget it. */
class Orders {
    record User(String name, boolean support) {}

    record Order(int id, String owner, String address) {}

    private final Map<Integer, Order> orders;

    Orders(Map<Integer, Order> orders) {
        this.orders = Map.copyOf(orders);
    }

    /** Wrong: being logged in is not the same as being allowed. */
    Optional<Order> findUnsafe(int id) {
        return Optional.ofNullable(orders.get(id));
    }

    /** The same empty answer for "does not exist" and "not yours". */
    Optional<Order> find(User user, int id) {
        return findUnsafe(id).filter(order -> user.support() || order.owner().equals(user.name()));
    }
}
```

`AccessDemo.java`:

```java
import java.util.Map;

public class AccessDemo {
    public static void main(String[] args) {
        Orders orders = new Orders(Map.of(
                1, new Orders.Order(1, "Lan", "12 Tran Phu, Hue"),
                2, new Orders.Order(2, "Minh", "5 Le Loi, Hue")));
        Orders.User lan = new Orders.User("Lan", false);
        System.out.println("unsafe, Lan opens /orders/2: " + orders.findUnsafe(2));
        System.out.println("safe, Lan opens /orders/2:   " + orders.find(lan, 2));
        System.out.println("safe, Lan opens /orders/99:  " + orders.find(lan, 99));
        System.out.println("safe, Lan opens /orders/1:   " + orders.find(lan, 1).isPresent());
    }
}
```

```
unsafe, Lan opens /orders/2: Optional[Order[id=2, owner=Minh, address=5 Le Loi, Hue]]
safe, Lan opens /orders/2:   Optional.empty
safe, Lan opens /orders/99:  Optional.empty
safe, Lan opens /orders/1:   true
```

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

`PathDemo.java`:

```java
import java.nio.file.Path;

public class PathDemo {
    static Path unsafe(Path uploads, String name) {
        return uploads.resolve(name).normalize();
    }

    static Path safe(Path uploads, String name) {
        Path root = uploads.toAbsolutePath().normalize();
        Path file = root.resolve(name).normalize();
        if (!file.startsWith(root) || file.equals(root)) {
            throw new IllegalArgumentException("not inside the upload folder");
        }
        return file;
    }

    public static void main(String[] args) {
        Path uploads = Path.of("/srv/shop/uploads");
        for (String name : new String[] {"logo.png", "../../../etc/passwd", "/etc/passwd"}) {
            String answer;
            try {
                answer = safe(uploads, name).toString();
            } catch (IllegalArgumentException error) {
                answer = "rejected, " + error.getMessage();
            }
            System.out.println(name + "\n  unsafe: " + unsafe(uploads, name) + "\n  safe:   " + answer);
        }
    }
}
```

```
logo.png
  unsafe: /srv/shop/uploads/logo.png
  safe:   /srv/shop/uploads/logo.png
../../../etc/passwd
  unsafe: /etc/passwd
  safe:   rejected, not inside the upload folder
/etc/passwd
  unsafe: /etc/passwd
  safe:   rejected, not inside the upload folder
```

Đáp án: `normalize()` và `startsWith`. `Path.startsWith` so theo từng thành phần, nên `/srv/uploads-old` không bị nhầm là nằm trong `/srv/uploads`; so bằng `String.startsWith` thì nhầm. Nếu trong thư mục có thể có liên kết tượng trưng, kiểm tra thêm bằng `toRealPath()`. Cách an toàn hơn nữa: tự đặt tên file, chỉ lưu tên gốc trong cơ sở dữ liệu.

## Injection nhìn từ bên trong

`InjectionDemo.java`:

```java
import java.util.List;

public class InjectionDemo {
    public static void main(String[] args) {
        String name = "x' OR '1'='1";
        System.out.println("SELECT * FROM users WHERE name = '" + name + "'");

        String file = "photo.png; rm -rf /";
        System.out.println("sh -c \"convert " + file + "\"");
        System.out.println("arguments: " + new ProcessBuilder(List.of("convert", file)).command());
    }
}
```

```
SELECT * FROM users WHERE name = 'x' OR '1'='1'
sh -c "convert photo.png; rm -rf /"
arguments: [convert, photo.png; rm -rf /]
```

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
