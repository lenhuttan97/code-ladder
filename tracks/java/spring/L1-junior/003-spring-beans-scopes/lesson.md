---
title: "Phạm vi và vòng đời bean"
track: java/spring
level: L1
prereqs:
  - tracks/java/spring/L1-junior/002-spring-beans-def
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-framework/reference/core/beans/factory-scopes.html  # singleton là mặc định, prototype không được gọi callback hủy
  - https://docs.spring.io/spring-framework/reference/core/beans/factory-nature.html  # @PostConstruct, @PreDestroy, khuyến cáo không làm việc nặng trong @PostConstruct
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt scope `singleton` và `prototype`.
2. Viết callback `@PostConstruct` và `@PreDestroy`.
3. Đoán được thứ tự khởi tạo và đóng.
4. Tránh bẫy prototype nằm trong singleton.

# Giải thích

Bài 001 cho biết mặc định mỗi bean chỉ có một đối tượng. Bài này nói tại sao điều đó quan trọng và khi nào cần khác.

## 1. Scope

**Scope** quyết định khi nào container tạo đối tượng mới.

| Scope | Mỗi lần xin | Dùng cho |
|---|---|---|
| `singleton` (mặc định) | cùng một đối tượng | service, repository: không giữ dữ liệu của riêng ai |
| `prototype` | đối tượng mới | đối tượng có trạng thái riêng, dùng một lần |

Ứng dụng web có thêm `request` và `session` (bài về MVC). Vì singleton được mọi luồng dùng chung, **đừng để trạng thái của một người dùng trong trường của nó**.

## 2. Callback vòng đời

```text
constructor  →  tiêm phụ thuộc  →  @PostConstruct  →  bean được dùng  →  @PreDestroy (khi context đóng)
```

`@PostConstruct` chạy khi mọi phụ thuộc đã có: chỗ để kiểm cấu hình hay mở tài nguyên. `@PreDestroy` để trả lại. Hai annotation thuộc `jakarta.annotation`.

Container đóng theo thứ tự ngược: bean phụ thuộc được đóng trước bean nó dựa vào.

## 3. Prototype không được dọn hộ

Container tạo prototype, đưa cho bạn rồi quên. Vì vậy `@PreDestroy` của prototype **không được gọi**.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): xem thứ tự

`demo/Main.java`:

```java
package demo;

import jakarta.annotation.PostConstruct;
import jakarta.annotation.PreDestroy;
import org.springframework.beans.factory.config.ConfigurableBeanFactory;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Scope;

class ConnectionPool {
    ConnectionPool() {
        System.out.println("1. constructor");
    }

    @PostConstruct
    void open() {
        System.out.println("2. @PostConstruct: mở kết nối");
    }

    @PreDestroy
    void close() {
        System.out.println("3. @PreDestroy: đóng kết nối");
    }
}

@Scope(ConfigurableBeanFactory.SCOPE_PROTOTYPE)
class Cart {}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(ConnectionPool.class, Cart.class)) {
            System.out.println("singleton cùng đối tượng: "
                    + (context.getBean(ConnectionPool.class) == context.getBean(ConnectionPool.class)));
            System.out.println("prototype cùng đối tượng: " + (context.getBean(Cart.class) == context.getBean(Cart.class)));
            System.out.println("sắp đóng context");
        }
    }
}
```

```
1. constructor
2. @PostConstruct: mở kết nối
singleton cùng đối tượng: true
prototype cùng đối tượng: false
sắp đóng context
3. @PreDestroy: đóng kết nối
```

- Bean singleton được tạo ngay khi context khởi động, trước dòng in đầu tiên của `main` trong khối `try`.
- Hai lần xin `ConnectionPool` ra một đối tượng; hai lần xin `Cart` ra hai.
- `@PreDestroy` chạy khi khối `try` đóng context. Nếu chương trình bị giết đột ngột thì không có gì chạy.

## Cùng làm (We Do): đoán thứ tự

`Service` cần `Repository`, cả hai có `@PostConstruct` và `@PreDestroy`. Điền bốn dòng còn thiếu:

```text
repository mở
____
-- đang chạy --
____
____
```

Gợi ý: khởi tạo cái được cần trước; đóng theo chiều ngược.

Đáp án:

```
repository mở
service bắt đầu
-- đang chạy --
service dừng
repository đóng
```

## Tự làm (You Do)

1. `Checkout` cần một giỏ **mới** mỗi lần. Dùng `ObjectProvider<Cart>` (`youDo1/`).
2. Một lớp `AutoCloseable` khai bằng `@Bean`: kiểm tra `close()` có được gọi không (`youDo2/`).
3. Gắn `@Lazy` cho một bean nặng và xem nó được tạo lúc nào (`youDo3/`).

```
mỗi lần một giỏ mới: true
```

```
đang chạy
Printer.close() được gọi
```

```
Eager được tạo
context đã sẵn sàng
Heavy được tạo
```

# Lỗi hay gặp

**Tiêm prototype vào singleton** (`misconceptionPrototype/Main.java`): `Checkout` nhận `Cart` qua constructor.

```
1. hai lần lấy cùng một giỏ: true
2. context đã đóng, @PreDestroy của prototype không chạy
```

`Checkout` chỉ được tạo một lần, nên nó chỉ xin giỏ một lần. Mọi khách chung một giỏ. Dùng `ObjectProvider` như You Do 1. Dòng thứ hai cũng cho thấy `@PreDestroy` không chạy.

**Kiểm cấu hình thất bại** (`brokenInit/Main.java`):

```
BeanCreationException
nguyên nhân: thiếu url
```

Lỗi trong `@PostConstruct` làm cả context không khởi động. Đó là điều mong muốn: hỏng sớm, không chạy với cấu hình thiếu.

Hai lỗi khác:

- **Làm việc lâu trong `@PostConstruct`** (tải dữ liệu lớn, gọi mạng chậm): nó chặn khởi động, và tài liệu khuyến cáo tránh vì có thể gây khóa chéo.
- **Lưu giỏ hàng trong trường của service singleton.** Người dùng thấy dữ liệu của nhau khi chạy đồng thời.

# Tóm tắt

- Mặc định singleton; prototype tạo mới mỗi lần xin.
- `@PostConstruct` sau khi tiêm xong, `@PreDestroy` khi context đóng.
- Đóng theo thứ tự ngược với khởi tạo.
- Prototype không được gọi callback hủy.
- Cần prototype trong singleton thì xin qua `ObjectProvider`.

Bài tiếp theo: `004-spring-profiles`, đổi cấu hình theo môi trường.
