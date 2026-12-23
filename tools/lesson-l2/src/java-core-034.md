title: Sealed và pattern matching: xử lý đủ mọi trường hợp
+ https://openjdk.org/jeps/440
+ https://docs.oracle.com/en/java/javase/21/language/pattern-matching.html

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo một nhóm kiểu đóng bằng `sealed`.
2. Viết `switch` theo kiểu, có điều kiện `when`, và tách record ngay trong `case`.
3. Để trình biên dịch báo khi thiếu một trường hợp.
4. Chọn giữa đa hình (bài 017) và `switch` theo kiểu.

# Giải thích

Bài 021 viết interface mà **ai cũng** cài được. Đôi khi bạn muốn ngược lại: "thanh toán chỉ có thể là tiền mặt, thẻ hoặc chuyển khoản, hết". Bài 022 dùng `enum` cho danh sách cố định, nhưng mọi giá trị enum có cùng các trường. Ở đây mỗi loại mang dữ liệu **khác nhau**:
thẻ có số cuối, chuyển khoản có tên ngân hàng.

- **`sealed`**: interface liệt kê hết những ai được phép cài nó, bằng `permits`. Các kiểu nằm cùng file thì bỏ `permits` cũng được.
- **Pattern matching**: vừa hỏi "có phải kiểu này không?", vừa lấy ra biến có đúng kiểu.

Ghép lại: trình biên dịch biết **đủ** các trường hợp, nên `switch` không cần `default`. Thêm một loại thanh toán mới, mọi `switch` chưa xử lý nó sẽ **không biên dịch được**. Đó là lợi ích lớn nhất.

## Các dạng pattern

| Viết | Khớp khi |
|---|---|
| `case Card card` | là `Card`, đặt tên `card` |
| `case Card card when card.foreign()` | là `Card` **và** điều kiện đúng |
| `case Card(String digits, boolean foreign)` | là `Card`, lấy luôn các thành phần |
| `case null` | là `null` |

Các `case` được thử từ trên xuống, nên trường hợp hẹp phải đứng trước. Mọi thứ trong bài đều là tính năng chính thức của Java 21.

# Ví dụ

## Ví dụ mẫu (I Do)

### Các loại thanh toán

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

`fee` cần cả đối tượng nên đặt tên `card`; `describe` chỉ cần các thành phần nên tách ra luôn.

### `instanceof` không phải ép kiểu nữa

@@code InstanceOf.java

Kết quả của `InstanceOf.java`:

@@out InstanceOf.java

`text` dùng được ngay sau `&&`. `kind` nhận `Object`, một kiểu mở, nên **phải** có `default`.

### Cấu trúc lồng nhau

@@code Expression.java

Kết quả của `Expression.java`:

@@out Expression.java

Pattern lồng được vào nhau: `Add(Expr left, Num(int zero)) when zero == 0` khớp đúng "cộng với số 0". Trình biên dịch, bộ đọc JSON và công cụ tính thuế đều có hình dạng như thế này.

## Cùng làm (We Do): kết quả hoặc lỗi

```java
____ interface Result<T> {}
record Success<T>(T value) implements Result<T> {}
record Failure<T>(String reason) implements Result<T> {}

static String message(Result<Integer> result) {
    return switch (result) {
        case Success<Integer>(Integer age) ____ age < 18 -> "chưa đủ tuổi";
        case Success<Integer>(Integer age) -> "chào mừng";
        case ____ -> "lỗi: " + reason;
    };
}
```

Gợi ý: có cần `default` không? Đổi chỗ hai `case Success` thì sao?

Đáp án (`WeDo.java`): `sealed`, `when`, `Failure<Integer>(String reason)`. Không cần `default`.

@@code WeDo.java

@@out WeDo.java

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. Đơn hàng có các sự kiện: tạo (tổng tiền), trả tiền (số tiền), hoàn tiền (số tiền, lý do), hủy. Tính trạng thái cuối cùng từ danh sách sự kiện. Trả tiền cho đơn đã hủy thì báo lỗi.
2. Thêm sự kiện `Shipped(String code)`. Trình biên dịch chỉ ra những chỗ nào phải sửa?

@@code YouDo.java

@@out YouDo.java

## Đa hình hay `switch`?

| Tình huống | Chọn |
|---|---|
| hay thêm **loại** mới, ít thêm thao tác | phương thức trong interface, mỗi loại tự cài |
| các loại cố định, hay thêm **thao tác** mới | `sealed` và `switch` |
| người ngoài cần thêm loại của họ | interface thường, không `sealed` |

# Lỗi hay gặp

1. **Thiếu một trường hợp** (`BrokenMissingCase.java`):

@@out BrokenMissingCase.java

   Đây là lời nhắc có ích. Hãy xử lý `Triangle`.

2. **Thêm `default` vào `switch` trên kiểu `sealed` để hết lỗi.** Code biên dịch được, nhưng từ đó về sau loại mới sẽ âm thầm rơi vào `default`. Bạn vừa tắt mất lợi ích chính.
3. **Đặt trường hợp rộng lên trước** (`BrokenOrder.java`):

@@out BrokenOrder.java

   *Dominated* nghĩa là dòng trên đã nuốt hết. Đưa dòng có `when` lên trước.

4. **Quên `null`.** `switch` trên giá trị `null` mà không có `case null` thì ném `NullPointerException`.

# Tóm tắt

- `sealed` khóa danh sách kiểu con.
- `switch` theo kiểu, kèm `when`, tách được cả record.
- Đủ mọi trường hợp thì không cần `default`, và đừng thêm nó.
- Trường hợp hẹp đứng trước.

Bài tiếp theo: `035-junit`, viết test tự động bằng thư viện chuẩn của cộng đồng Java.
=====QUIZ
# Quiz: Sealed và pattern matching

Trả lời mà không mở lại bài.

1. `sealed` khác interface thường ở điểm nào? Khác `enum` ở điểm nào?
2. Viết lại bằng một dòng `if`: `if (o instanceof Order) { Order x = (Order) o; if (x.total() > 0) ... }`.
3. Vì sao `switch` trên kiểu `sealed` không cần `default`?
4. Thêm loại `Wallet` vào `Payment`. Chuyện gì xảy ra với các `switch` đang có, khi có và khi không có `default`?
5. Đoán kết quả của `size(500)`, hoặc nói vì sao không biên dịch:

   ```java
   case Integer n -> "số";
   case Integer n when n > 100 -> "số lớn";
   ```

6. Viết `case` lấy ra `street` từ `record Customer(String name, Address address)` và `record Address(String street)`.
7. Thư viện cho phép người dùng tự thêm loại xuất file (PDF, Excel, ...). Có nên dùng `sealed` không?
8. `switch (value)` với `value` là `null` thì sao?

<details><summary>Đáp án gợi ý</summary>

1. Chỉ các kiểu được liệt kê mới cài được. Enum là danh sách giá trị cùng dạng; ở đây mỗi kiểu có dữ liệu riêng và tạo được nhiều đối tượng.
2. `if (o instanceof Order x && x.total() > 0)`.
3. Trình biên dịch biết đủ mọi kiểu con.
4. Không có `default`: lỗi biên dịch ở từng chỗ cần sửa. Có `default`: âm thầm chạy nhánh đó.
5. Không biên dịch: dòng trên đã khớp mọi `Integer`.
6. `case Customer(String name, Address(String street)) -> ...`
7. Không: danh sách phải mở.
8. `NullPointerException`, trừ khi có `case null`.

</details>
