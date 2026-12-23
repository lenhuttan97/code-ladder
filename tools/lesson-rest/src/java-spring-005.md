title: Sự kiện ứng dụng
+ https://docs.spring.io/spring-framework/reference/core/beans.html  # mục lục phần IoC container
+ https://docs.spring.io/spring-framework/reference/core/beans/context-introduction.html  # publishEvent, @EventListener, mặc định đồng bộ, điều kiện, thứ tự

# Mục tiêu

Sau bài này, người học làm được:

1. Định nghĩa sự kiện và phát nó bằng `ApplicationEventPublisher`.
2. Viết `@EventListener`, sắp thứ tự và lọc bằng điều kiện.
3. Giải thích "đồng bộ" nghĩa là gì ở đây và hệ quả khi listener lỗi.
4. Biết khi nào gọi thẳng tốt hơn phát sự kiện.

# Giải thích

Đặt đơn xong phải gửi mail, giữ hàng, ghi nhật ký. Nếu `OrderService` gọi cả ba, mỗi việc mới lại phải sửa nó. Với **sự kiện**, nó chỉ thông báo "đã đặt đơn", ai quan tâm thì nghe.

## 1. Ba phần

```java
record OrderPlaced(String id, long total) {}          // sự kiện: dữ liệu bất biến
events.publishEvent(new OrderPlaced(id, total));      // phát
@EventListener void reserve(OrderPlaced event) {...}  // nghe
```

`ApplicationEventPublisher` được tiêm qua constructor như mọi bean. Listener là phương thức của một bean, nhận đúng **một** tham số; kiểu của tham số quyết định nó nghe gì. Nghe một interface thì nhận mọi sự kiện implement nó.

## 2. Đồng bộ

Mặc định `publishEvent` gọi từng listener **ngay trên luồng đang chạy** và chỉ trả về khi tất cả xong. Hệ quả:

- listener chậm làm người phát chậm;
- listener ném lỗi thì lỗi bay ngược lên người phát, các listener sau không chạy;
- ưu điểm: listener nằm trong cùng giao dịch của người phát.

Muốn chạy nền phải cấu hình thêm (`@Async`), và khi đó các hệ quả trên đổi hết.

## 3. Thứ tự và điều kiện

`@Order(1)` chạy trước `@Order(2)`. `condition` là biểu thức lọc: `@EventListener(condition = "#event.total() > 1000000")`.

Sự kiện này chỉ sống trong **một** tiến trình. Gửi giữa các dịch vụ là việc của message queue (track `queue`).

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): đặt đơn

@@code demo/Main.java

@@out demo.txt

Chú ý vị trí của "publishEvent đã trả về": sau cả hai listener, và listener chạy trên luồng `main`. Giữ hàng đứng trước gửi mail nhờ `@Order`, không phải nhờ thứ tự đăng ký lớp.

## Cùng làm (We Do): một nhật ký cho mọi sự kiện

```java
interface ShopEvent { String describe(); }
record Paid(String id) implements ShopEvent { ... }
record Cancelled(String id) implements ShopEvent { ... }

class AuditLog {
    @____
    void record(____ event) {
        System.out.println("nhật ký: " + event.describe());
    }
}
```

Gợi ý: kiểu nào bao cả hai sự kiện?

Đáp án: `EventListener`, `ShopEvent`.

@@out weDo.txt

## Tự làm (You Do)

1. Chỉ duyệt đơn lớn hơn một triệu bằng `condition` (`youDo1/`).
2. Listener **trả về** một sự kiện mới, sự kiện đó được phát tiếp (`youDo2/`).
3. Kiểm tra bằng listener ghi lại: đăng ký sai email thì không có sự kiện nào (`youDo3/`).

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Tưởng listener lỗi không ảnh hưởng người phát** (`misconceptionThrow/Main.java`):

@@out misconceptionThrow.txt

Gửi mail lỗi làm việc xuất kho bị bỏ qua, và người phát nhận ngoại lệ. Việc phụ không được phép làm hỏng việc chính thì bắt lỗi trong listener, hoặc đưa nó sang chạy sau.

**Listener hai tham số** (`brokenTwoParameters/Main.java`):

@@out brokenTwoParameters.txt

Hai lỗi khác:

- **Quên đăng ký lớp listener.** Không có lỗi nào: sự kiện phát ra và không ai nghe.
- **Dùng sự kiện cho việc bắt buộc.** Nếu không giữ được hàng thì đơn không hợp lệ, hãy gọi thẳng `stock.reserve(...)`: đọc code thấy ngay, và trình biên dịch bắt được khi thiếu.

Gửi mail **sau khi** giao dịch database chốt là việc của `@TransactionalEventListener`, học cùng giao dịch ở `011-spring-transactions`.

# Tóm tắt

- Sự kiện là record bất biến; phát bằng `ApplicationEventPublisher`.
- `@EventListener` nhận một tham số, kiểu quyết định nghe gì.
- Mặc định đồng bộ, cùng luồng; lỗi của listener tới người phát.
- `@Order` sắp thứ tự, `condition` lọc.
- Việc bắt buộc thì gọi thẳng.

Bài tiếp theo: `006-mini-project-config-service`.
=====QUIZ
# Quiz: sự kiện ứng dụng

Trả lời mà không mở lại bài.

1. Ba phần của một luồng sự kiện?
2. `publishEvent` trả về lúc nào theo mặc định?
3. Listener đầu ném lỗi. Listener thứ hai có chạy không?
4. Muốn một listener nghe nhiều loại sự kiện thì làm sao?
5. Listener trả về một record. Chuyện gì xảy ra?
6. Sự kiện phát ra mà không thấy gì. Nguyên nhân đầu tiên cần kiểm?
7. Sự kiện Spring có tới được dịch vụ khác không?
8. Khi nào không nên dùng sự kiện?

<details><summary>Đáp án gợi ý</summary>

1. Sự kiện, nơi phát, listener.
2. Sau khi mọi listener xong.
3. Không. Sai thường gặp: có.
4. Tham số kiểu cha hoặc interface chung.
5. Nó được phát thành sự kiện mới.
6. Lớp listener đã được đăng ký hay quét chưa.
7. Không, chỉ trong một tiến trình.
8. Khi việc đó bắt buộc phải thành công cùng việc chính và cần thấy rõ trong code.

</details>
