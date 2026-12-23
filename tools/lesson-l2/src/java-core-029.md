title: Stream và Optional: dây chuyền xử lý dữ liệu
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/package-summary.html
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Optional.html

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lại vòng lặp lọc, biến đổi, gom thành một pipeline.
2. Phân biệt bước trung gian với bước cuối, và giải thích vì sao stream "lười".
3. Gom nhóm và đếm bằng `Collectors`.
4. Dùng `Optional` cho kết quả có thể vắng mặt, thay cho `null`.

# Giải thích

Bài 028 ghép các hành vi nhỏ. **Stream** cho chúng một dây chuyền: dữ liệu đi qua từng trạm, mỗi trạm làm một việc.

```text
orders.stream()  ──> filter ──> sorted ──> map ──> toList
   nguồn             └──── trung gian ─────┘       cuối
```

- **Trung gian** (`filter`, `map`, `sorted`, `distinct`, `limit`, `flatMap`): trả về stream khác, **chưa chạy gì**.
- **Cuối** (`toList`, `sum`, `count`, `findFirst`, `collect`, `forEach`): kéo dữ liệu qua và cho ra kết quả. Mỗi stream chỉ có một lần.

Stream không chứa dữ liệu và không sửa nguồn. Nó mô tả một phép tính.

## Optional

Phương thức tìm kiếm có thể không tìm thấy. Trả về `null` thì người gọi rất dễ quên kiểm tra. `Optional<User>` là cái hộp có thể rỗng, và **kiểu trả về** nói rõ điều đó. Người gọi buộc phải quyết định: rỗng thì sao?

# Ví dụ

## Ví dụ mẫu (I Do)

### Cùng một việc, hai cách viết

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

Bản stream đọc như câu yêu cầu: "đơn đã trả, sắp giảm theo tổng, lấy tên khách". `mapToInt` chuyển sang `IntStream`, nơi có `sum`, `average`, `max`.

### Gom nhóm

@@code Collecting.java

Kết quả của `Collecting.java`:

@@out Collecting.java

`groupingBy(khóa, loại Map, việc làm với mỗi nhóm)`. Đây là `GROUP BY` của SQL, viết bằng Java.

### Lười, và dừng sớm

@@code Lazy.java

Kết quả của `Lazy.java`:

@@out Lazy.java

- `đã dựng dây chuyền` in **trước** mọi dòng `xét`: chưa có bước cuối thì chưa có gì chạy.
- Chỉ xét 1 và 2. `findFirst` có đáp án là dừng, không xét 3, 4, 5.
- Từng phần tử đi **hết** dây chuyền rồi mới tới phần tử sau. Nhờ vậy dãy vô hạn `iterate` cộng `limit` chạy được.

### Optional

@@code Optionals.java

Kết quả của `Optionals.java`:

@@out Optionals.java

`map` trên hộp rỗng cho hộp rỗng, và `map` mà trả về `null` cũng cho hộp rỗng. Người dùng 2 không có email, người dùng 9 không tồn tại; cùng một chuỗi lệnh xử lý cả hai mà không có câu `if` nào.

## Cùng làm (We Do): học sinh đạt

```java
List<String> passed = students.stream()
        .____(student -> student.score() >= 5)
        .____(Student::name)
        .sorted()
        .____();
double average = students.stream()
        .____(Student::score)
        .average()
        .____(0);
```

Gợi ý: `average()` trên danh sách rỗng không có đáp án, vậy nó trả về kiểu gì?

Đáp án (`WeDo.java`):

@@code WeDo.java

@@out WeDo.java

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `topWords(text, count)`: các từ xuất hiện nhiều nhất; bằng nhau thì theo bảng chữ cái.
2. `productsSold(orders)`: mỗi đơn có nhiều sản phẩm. Trả về mọi sản phẩm đã bán, không trùng, đã sắp. Gợi ý: `flatMap` trải phẳng danh sách lồng nhau.
3. `longest(words)`: từ dài nhất. Danh sách rỗng thì trả về gì?

@@code YouDo.java

@@out YouDo.java

## Khi nào không dùng stream?

Khi cần `break` phức tạp, sửa nhiều biến cùng lúc, xử lý lỗi checked, hoặc khi vòng lặp ba dòng dễ đọc hơn. Stream không tự nhanh hơn. Đừng thêm `parallelStream()` nếu chưa đo.

# Lỗi hay gặp

@@code Misconceptions.java

Kết quả của `Misconceptions.java`:

@@out Misconceptions.java

1. **Dùng một stream hai lần.** Gọi `.stream()` lại từ danh sách.
2. **`toMap` với khóa trùng.** Truyền thêm hàm quyết định giữ cái nào: `toMap(k, v, (cũ, mới) -> mới)`, hoặc dùng `groupingBy`.
3. **`Optional.get()` không kiểm tra.** Chẳng khác gì `NullPointerException`. Dùng `orElse`, `orElseThrow`, `ifPresent`.
4. **Sửa danh sách từ `toList()`.** Nó không sửa được. Cần sửa thì `collect(Collectors.toCollection(ArrayList::new))`.
5. **Quên bước cuối.** Danh sách `seen` rỗng: không có gì chạy cả, và không có cảnh báo.
6. **Dùng `Optional` làm trường của lớp hoặc tham số.** Nó sinh ra cho **kiểu trả về**. Danh sách không có gì thì trả về danh sách rỗng, không phải `Optional<List>`.

# Tóm tắt

- Nguồn, các bước trung gian, một bước cuối.
- Lười: chỉ chạy khi có bước cuối, và dừng ngay khi đủ.
- `groupingBy` để gom nhóm, `flatMap` để trải phẳng, `mapToInt` để tính số.
- `Optional` nói rõ "có thể không có" ngay trong kiểu trả về.

Bài tiếp theo: `030-records`, lớp dữ liệu một dòng mà các ví dụ này đã dùng.
=====QUIZ
# Quiz: Stream và Optional

Trả lời mà không mở lại bài.

1. Xếp vào trung gian hay cuối: `map`, `count`, `filter`, `toList`, `sorted`, `findFirst`.
2. Đoán những gì được in: `Stream.of(1, 2, 3).filter(n -> { System.out.println(n); return n > 1; });`
3. Viết pipeline: tổng tiền các đơn của khách "Lan" trong `List<Order>`.
4. `map` và `flatMap` khác nhau thế nào? Cho ví dụ cần `flatMap`.
5. `findUser(id).get()` nguy hiểm ở đâu? Viết lại để trả về "Khách" khi không có.
6. `Collectors.toMap(User::city, u -> u)` ném `IllegalStateException` trên dữ liệu thật. Vì sao?
7. Với `[1..1000]`, `filter(chẵn).map(bình phương).findFirst()` xét bao nhiêu phần tử?
8. Phương thức `List<Order> findOrders(...)` không tìm thấy gì. Nên trả về `null`, `Optional.empty()` hay danh sách rỗng?

<details><summary>Đáp án gợi ý</summary>

1. Trung gian: `map`, `filter`, `sorted`. Cuối: `count`, `toList`, `findFirst`.
2. Không in gì: thiếu bước cuối.
3. `orders.stream().filter(o -> o.customer().equals("Lan")).mapToInt(Order::total).sum()`.
4. `flatMap` nhận hàm trả về stream rồi nối tất cả lại. Danh sách đơn, mỗi đơn nhiều sản phẩm.
5. Rỗng thì ném `NoSuchElementException`. `findUser(id).map(User::name).orElse("Khách")`.
6. Hai người cùng thành phố, tức trùng khóa. Dùng `groupingBy` hoặc hàm gộp.
7. Hai: 1 bị loại, 2 là đáp án.
8. Danh sách rỗng.

</details>
