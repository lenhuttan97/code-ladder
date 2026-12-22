---
title: "Phân lớp và DTO: thứ nào được đi ra ngoài?"
track: java/core
level: L3
prereqs:
  - tracks/java/core/L3-senior/039-design-patterns
  - tracks/java/core/L2-mid/030-records
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/what-are-dtos-java/
  - https://martinfowler.com/eaaCatalog/dataTransferObject.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đặt code vào đúng lớp: giao tiếp, nghiệp vụ, lưu trữ.
2. Viết DTO vào và DTO ra bằng `record`, và ánh xạ rõ ràng.
3. Chỉ ra hai lỗ hổng khi dùng thẳng entity làm dữ liệu vào ra.
4. Phân biệt "không gửi" với "gửi rỗng" khi cập nhật một phần.

# Giải thích

## Ba lớp

| Lớp | Biết gì | Không được biết |
|---|---|---|
| **Giao tiếp** (controller, CLI) | HTTP, JSON, tham số | Câu SQL, luật giảm giá |
| **Nghiệp vụ** (service, domain) | Luật | HTTP, SQL |
| **Lưu trữ** (repository) | Bảng, câu truy vấn | Luật, HTTP |

Mũi tên phụ thuộc chỉ **vào trong**: lớp ngoài gọi lớp trong. Lớp nghiệp vụ khai báo interface `UserRepository`, lớp lưu trữ cài đặt nó. Đây là chữ D của bài 038 ở cỡ ứng dụng.

## Entity và DTO

- **Entity**: đối tượng nghiệp vụ, có định danh và luật, gắn với dữ liệu được lưu.
- **DTO** (data transfer object): chỉ mang dữ liệu qua ranh giới, không có luật.

Chúng thay đổi vì lý do khác nhau. Đổi tên cột trong database không nên làm hỏng ứng dụng di động của khách. Tách ra thì mỗi bên đổi riêng, và phần ánh xạ là nơi hai bên gặp nhau.

# Ví dụ

## Ví dụ mẫu (I Do): đăng ký người dùng

```java
import java.util.HashMap;
import java.util.Map;
import java.util.Optional;

public class Demo {
    // ---- domain: the rules, no idea who calls or where it is stored
    static class User {
        private final long id;
        private final String email;
        private final String passwordHash;
        private boolean blocked;

        User(long id, String email, String passwordHash) {
            if (!email.contains("@")) {
                throw new IllegalArgumentException("invalid email");
            }
            this.id = id;
            this.email = email;
            this.passwordHash = passwordHash;
        }

        void block() { blocked = true; }
        long id() { return id; }
        String email() { return email; }
        String passwordHash() { return passwordHash; }
        boolean isBlocked() { return blocked; }
    }

    interface UserRepository {
        User save(User user);
        Optional<User> find(long id);
        long nextId();
    }

    // ---- service: one method per use case
    record RegisterRequest(String email, String password) {}

    record UserResponse(long id, String email, boolean active) {
        static UserResponse from(User user) {
            return new UserResponse(user.id(), user.email(), !user.isBlocked());
        }
    }

    static class UserService {
        private final UserRepository users;

        UserService(UserRepository users) { this.users = users; }

        UserResponse register(RegisterRequest request) {
            User user = new User(users.nextId(), request.email().strip().toLowerCase(), hash(request.password()));
            return UserResponse.from(users.save(user));
        }

        Optional<UserResponse> find(long id) {
            return users.find(id).map(UserResponse::from);
        }

        private String hash(String password) { return "hash-of-" + password.length() + "-chars"; }
    }

    // ---- infrastructure: replaceable
    static class InMemoryUsers implements UserRepository {
        private final Map<Long, User> rows = new HashMap<>();

        public User save(User user) { rows.put(user.id(), user); return user; }
        public Optional<User> find(long id) { return Optional.ofNullable(rows.get(id)); }
        public long nextId() { return rows.size() + 1; }
    }

    public static void main(String[] args) {
        UserService service = new UserService(new InMemoryUsers());
        System.out.println(service.register(new RegisterRequest(" Lan@Example.com ", "s3cret")));
        System.out.println(service.find(1));
        System.out.println(service.find(99));
    }
}
```

```
UserResponse[id=1, email=lan@example.com, active=true]
Optional[UserResponse[id=1, email=lan@example.com, active=true]]
Optional.empty
```

- `RegisterRequest` có `password`, `UserResponse` thì không. Hai chiều là hai kiểu khác nhau.
- `User` không có `setPassword` hay `setId`. Muốn khóa tài khoản thì gọi `block()`, một hành động có tên.
- `UserResponse.from` là chỗ ánh xạ duy nhất. Trường `blocked` đổi thành `active` cho dễ hiểu ở phía ngoài.
- Hàm `hash` ở đây chỉ để minh họa. Ứng dụng thật dùng thuật toán chuyên cho mật khẩu như Argon2 hoặc bcrypt.

## Cùng làm (We Do): đơn hàng cho khách xem

Đơn có giá vốn và ghi chú nội bộ. Điền chỗ trống:

```java
record LineResponse(String product, int quantity, int total) {
    static LineResponse from(Line line) {
        return new LineResponse(line.product(), line.quantity(), ____);
    }
}

record OrderResponse(long id, List<____> lines, int total) { ... }
```

Gợi ý: khách cần giá vốn không? Tổng tiền nên tính ở đây hay bắt người nhận tự cộng?

Đáp án (`WeDo.java`):

```java
import java.util.List;

public class WeDo {
    record Line(String product, int quantity, int unitPrice, int costPrice) {}
    record Order(long id, List<Line> lines, String internalNote) {}

    record LineResponse(String product, int quantity, int total) {
        static LineResponse from(Line line) {
            return new LineResponse(line.product(), line.quantity(), line.quantity() * line.unitPrice());
        }
    }

    record OrderResponse(long id, List<LineResponse> lines, int total) {
        static OrderResponse from(Order order) {
            List<LineResponse> lines = order.lines().stream().map(LineResponse::from).toList();
            return new OrderResponse(order.id(), lines, lines.stream().mapToInt(LineResponse::total).sum());
        }
    }

    public static void main(String[] args) {
        Order order = new Order(7, List.of(new Line("pen", 2, 5, 3), new Line("book", 1, 30, 20)), "khách khó tính");
        System.out.println(OrderResponse.from(order));
    }
}
```

```
OrderResponse[id=7, lines=[LineResponse[product=pen, quantity=2, total=10], LineResponse[product=book, quantity=1, total=30]], total=40]
```

Không có `costPrice`, không có `internalNote`. Danh sách `lines` cũng phải là DTO; để nguyên `List<Line>` thì giá vốn vẫn lọt ra.

## Tự làm (You Do)

1. Cập nhật một phần (PATCH): khách gửi `{"name": "Lan Anh"}` thì giữ nguyên `bio`; gửi `{"bio": ""}` thì xóa `bio`. Làm sao phân biệt?
2. `validate(body)` kiểm tra hình dạng dữ liệu vào và trả **mọi** lỗi, không dừng ở lỗi đầu.
3. "Email phải có dấu @" và "email chưa ai dùng" nên kiểm tra ở lớp nào?

Lời giải bài 1 và 2 (`YouDo.java`):

```java
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Optional;

public class YouDo {
    /** Exercise 1: "not sent" and "sent as empty" are different things in a PATCH request. */
    record Profile(String name, String bio) {
        Profile apply(ProfilePatch patch) {
            return new Profile(patch.name().orElse(name), patch.bio().orElse(bio));
        }
    }

    record ProfilePatch(Optional<String> name, Optional<String> bio) {
        static ProfilePatch from(Map<String, String> body) {
            return new ProfilePatch(Optional.ofNullable(body.get("name")), Optional.ofNullable(body.get("bio")));
        }
    }

    /** Exercise 2: check the shape at the border and report every problem at once. */
    static Map<String, String> validate(Map<String, String> body) {
        Map<String, String> problems = new LinkedHashMap<>();
        if (body.getOrDefault("email", "").isBlank()) {
            problems.put("email", "required");
        }
        String age = body.getOrDefault("age", "");
        if (!age.matches("\\d{1,3}")) {
            problems.put("age", "must be a number");
        }
        return problems;
    }

    public static void main(String[] args) {
        Profile profile = new Profile("Lan", "Thích đọc sách");
        System.out.println(profile.apply(ProfilePatch.from(Map.of("name", "Lan Anh"))));
        System.out.println(profile.apply(ProfilePatch.from(Map.of("bio", ""))));
        System.out.println(validate(Map.of("age", "x")));
        System.out.println(validate(Map.of("email", "a@b.vn", "age", "20")));
    }
}
```

```
Profile[name=Lan Anh, bio=Thích đọc sách]
Profile[name=Lan, bio=]
{email=required, age=must be a number}
{}
```

Lời giải bài 3: hình dạng thì kiểm tra ngay ở ranh giới, và entity vẫn tự bảo vệ mình. "Chưa ai dùng" cần hỏi dữ liệu nên thuộc service, cộng thêm ràng buộc `UNIQUE` trong database.

# Lỗi hay gặp

## 1. Trả thẳng entity ra ngoài

```java
import java.lang.reflect.RecordComponent;

public class MisconceptionLeak {
    record UserEntity(long id, String email, String passwordHash) {}
    record UserResponse(long id, String email) {}

    /** Works like many JSON libraries: it writes every component it finds. */
    static String toJson(Record value) throws ReflectiveOperationException {
        StringBuilder json = new StringBuilder("{");
        for (RecordComponent part : value.getClass().getRecordComponents()) {
            if (json.length() > 1) {
                json.append(", ");
            }
            Object content = part.getAccessor().invoke(value);
            json.append('"').append(part.getName()).append("\": ");
            json.append(content instanceof Number ? content : "\"" + content + "\"");
        }
        return json.append('}').toString();
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        UserEntity entity = new UserEntity(1, "lan@example.com", "$2a$10$abc");
        System.out.println("entity: " + toJson(entity));
        System.out.println("DTO   : " + toJson(new UserResponse(entity.id(), entity.email())));
    }
}
```

```
entity: {"id": 1, "email": "lan@example.com", "passwordHash": "$2a$10$abc"}
DTO   : {"id": 1, "email": "lan@example.com"}
```

Vì sao: thư viện JSON ghi mọi trường nó thấy. Hôm nay `UserEntity` an toàn, mai ai đó thêm `passwordHash` và nó lọt ra mà không ai sửa dòng nào ở phần API.

Sửa: DTO liệt kê những gì **được phép** ra ngoài.

## 2. Chép mọi trường khách gửi vào entity

```java
import java.util.HashMap;
import java.util.Map;

public class MisconceptionMassAssignment {
    static Map<String, Object> user() {
        return new HashMap<>(Map.of("name", "Lan", "isAdmin", false));
    }

    record UpdateProfile(String name) {}

    public static void main(String[] args) {
        Map<String, Object> request = Map.of("name", "Lan Anh", "isAdmin", true);

        Map<String, Object> copied = user();
        copied.putAll(request);
        System.out.println("copy everything: isAdmin = " + copied.get("isAdmin"));

        Map<String, Object> mapped = user();
        UpdateProfile command = new UpdateProfile((String) request.get("name"));
        mapped.put("name", command.name());
        System.out.println("copy known fields: isAdmin = " + mapped.get("isAdmin") + ", name = " + mapped.get("name"));
    }
}
```

```
copy everything: isAdmin = true
copy known fields: isAdmin = false, name = Lan Anh
```

Vì sao: khách tự thêm `isAdmin` vào JSON. Lỗ hổng này gọi là **mass assignment**.

Sửa: DTO vào chỉ có những trường khách được phép đổi.

## 3. Quá nhiều tầng giống hệt nhau

Request, command, entity, entry, response đều cùng năm trường, và mỗi thay đổi phải sửa năm chỗ.

Sửa: bắt buộc có ở ranh giới ngoài cùng (vào và ra). Thêm tầng ở giữa khi hình dạng thật sự khác nhau.

# Tóm tắt

- Lớp ngoài phụ thuộc lớp trong; luật không biết HTTP và SQL.
- DTO vào và DTO ra là hai kiểu riêng.
- DTO là danh sách cho phép: chặn lộ dữ liệu và mass assignment.
- Ánh xạ nằm ở một chỗ, có tên.
- Với PATCH, "không gửi" khác "gửi rỗng".

Bài tiếp theo: `041-regex`, tìm và kiểm tra chuỗi theo mẫu.
