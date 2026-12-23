title: Record: lớp dữ liệu trong một dòng
+ https://openjdk.org/jeps/395
+ https://docs.oracle.com/en/java/javase/21/language/records.html

# Mục tiêu

Sau bài này, người học làm được:

1. Thay một lớp chỉ chứa dữ liệu bằng `record`, và nói rõ record tự có những gì.
2. Kiểm tra và chuẩn hóa dữ liệu trong constructor rút gọn.
3. "Sửa" một record bằng cách tạo bản mới.
4. Nhận ra khi nào record **chưa** thật sự bất biến, và khi nào không nên dùng record.

# Giải thích

Các bài trước đã dùng `record` như một lối tắt. Giờ ta xem nó là gì.

Lớp dữ liệu viết tay cần: trường `private final`, constructor, phương thức đọc, `equals`, `hashCode`, `toString`. Hơn 30 dòng, và thêm một trường là phải sửa bốn chỗ. Quên `hashCode` thì `HashMap` hỏng (bài 019).

```java
record Product(String name, int price) {}
```

Một dòng này có đủ tất cả. Phần trong ngoặc gọi là các **thành phần** (component). Record:

- **bất biến**: các trường là `final`, không có setter;
- so sánh **theo giá trị**: hai record cùng nội dung là bằng nhau;
- là lớp `final`, không kế thừa lớp khác và không bị kế thừa; vẫn `implements` interface được;
- phương thức đọc tên là `name()`, không phải `getName()`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Viết tay và record

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

### Kiểm tra dữ liệu, và tạo bản mới

@@code Compact.java

Kết quả của `Compact.java`:

@@out Compact.java

- `Money { ... }` không có ngoặc tham số: đó là **constructor rút gọn**. Nó chạy trước khi các trường được gán, nên bạn có thể kiểm tra và sửa lại giá trị của tham số.
- Nhờ chuẩn hóa, `"vnd"` và `"VND"` là cùng một loại tiền.
- `plus` và `withAmount` trả về đối tượng **mới**; `price` không đổi.
- `Money.dong(30_000)` là phương thức tạo có tên, đọc rõ hơn `new Money(30_000, "VND")`.

### Khóa ghép cho Map

@@code MapKey.java

Kết quả của `MapKey.java`:

@@out MapKey.java

Record khai báo được **ngay trong phương thức**, rất hợp cho kết quả trung gian của stream.

## Cùng làm (We Do): khoảng ngày

```java
record DateRange(int from, int to) {
    ____ {
        if (____) {
            throw new IllegalArgumentException(from + " đứng sau " + to);
        }
    }

    int days() {
        return ____;
    }

    boolean overlaps(DateRange other) {
        return ____ && ____;
    }
}
```

Gợi ý: từ ngày 3 tới ngày 7 là mấy ngày, tính cả hai đầu? Hai khoảng chồng nhau khi mỗi khoảng bắt đầu không muộn hơn lúc khoảng kia kết thúc.

Đáp án (`WeDo.java`):

@@code WeDo.java

@@out WeDo.java

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `Email(value)`: bỏ khoảng trắng, đổi sang chữ thường, từ chối chuỗi không giống email.
2. `Order(customer, items)`: danh sách bên trong không ai sửa được; `add(item)` trả về đơn mới.
3. `Circle` và `Square` cùng cài interface `Shape`.

@@code YouDo.java

@@out YouDo.java

Bài 1: khi một phương thức nhận `Email` thay vì `String`, nó biết chắc dữ liệu đã được kiểm tra.

## Khi nào không dùng record?

- Đối tượng có trạng thái thay đổi (giỏ hàng đang mở, kết nối mạng).
- Cần giấu cách lưu dữ liệu bên trong: record công khai mọi thành phần.
- Cần kế thừa từ một lớp khác.

# Lỗi hay gặp

1. **Gán lại trường** (`BrokenSetter.java`):

@@out BrokenSetter.java

   Viết phương thức trả về record mới.

2. **Tưởng record tự làm bất biến cả nội dung bên trong**, và **dùng mảng làm thành phần** (`Misconceptions.java`):

@@code Misconceptions.java

@@out Misconceptions.java

   Trường `items` không trỏ sang danh sách khác được, nhưng danh sách đó vẫn sửa được, từ hai phía. Dùng `List.copyOf` trong constructor. Mảng so theo địa chỉ, nên thay bằng `List`.

3. **Gọi `getName()`.** Record dùng `name()`.

# Tóm tắt

- Record: dữ liệu bất biến, so theo giá trị, có sẵn `equals`, `hashCode`, `toString`.
- Constructor rút gọn để kiểm tra và chuẩn hóa.
- Muốn đổi thì tạo bản mới.
- Danh sách bên trong cần `List.copyOf`.

Bài tiếp theo: `031-mini-project-data-processor`, ghép collection, generics, lambda, stream và record.
=====QUIZ
# Quiz: Record

Trả lời mà không mở lại bài.

1. `record Point(int x, int y) {}` tự có những gì?
2. Viết record `Age(int value)` không cho phép giá trị âm.
3. Vì sao record hợp làm khóa của `HashMap`?
4. `product.price = 5` có biên dịch không? Muốn có sản phẩm giá 5 thì làm thế nào?
5. Đoán kết quả: `new Point(1, 2).equals(new Point(1, 2))`. Với lớp thường không ghi đè `equals` thì sao?
6. Tìm lỗ hổng: `record Team(List<String> members) {}`.
7. Lớp `ShoppingCart` có `add`, `remove`, `checkout` làm thay đổi chính nó. Có nên là record không?
8. Muốn gom doanh thu theo (thành phố, năm) bằng `groupingBy`. Dùng gì làm khóa?

<details><summary>Đáp án gợi ý</summary>

1. Trường `final`, constructor, `x()`, `y()`, `equals`, `hashCode`, `toString`.
2. `record Age(int value) { Age { if (value < 0) throw new IllegalArgumentException("tuổi âm"); } }`
3. Bất biến, và `equals`, `hashCode` dựa trên giá trị.
4. Không. `new Product(product.name(), 5)`.
5. `true`; lớp thường cho `false`, vì so địa chỉ.
6. Danh sách truyền vào vẫn sửa được từ bên ngoài. `members = List.copyOf(members)` trong constructor.
7. Không: trạng thái của nó thay đổi.
8. Một record nhỏ `CityYear(String city, int year)`, khai báo ngay trong phương thức cũng được.

</details>
