title: Sắp xếp đối tượng: Comparable và Comparator
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Comparator.html

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích ý nghĩa của số âm, 0 và số dương mà phép so sánh trả về.
2. Cho lớp của mình một thứ tự tự nhiên bằng `Comparable`.
3. Tạo nhiều cách sắp xếp bằng `Comparator`, ghép nhiều tiêu chí.
4. Chọn đúng giữa hai cách, và tránh lỗi tràn số khi so sánh.

# Giải thích

Java biết sắp số và chuỗi. Với `Product` hay `Student` thì nó không biết phải so cái gì. Mọi thuật toán sắp xếp chỉ hỏi một câu: "a so với b thế nào?", và nhận một số nguyên:

- **âm**: a đứng trước b;
- **0**: ngang nhau;
- **dương**: a đứng sau b.

Có hai nơi đặt câu trả lời:

| | `Comparable<T>` | `Comparator<T>` |
|---|---|---|
| Nằm ở đâu | **trong** lớp | **bên ngoài** lớp |
| Phương thức | `a.compareTo(b)` | `compare(a, b)` |
| Mấy cách sắp | một, gọi là thứ tự tự nhiên | bao nhiêu cũng được |
| Dùng khi | ai cũng đồng ý một thứ tự (phiên bản, ngày tháng) | tùy màn hình: theo giá, theo tên, theo điểm |

Hỏi: "nếu chỉ nói *sắp xếp các đối tượng này*, người khác có tự hiểu theo cái gì không?". Có thì dùng `Comparable`. Không thì dùng `Comparator`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự tự nhiên của phiên bản

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

- So `major` trước; chỉ khi bằng nhau mới so `minor`.
- `1.10` đứng sau `1.9`, vì so số chứ không so chuỗi.
- Có `Comparable` thì `sort`, `max`, `TreeSet` đều dùng được ngay.

### Nhiều cách sắp cho cùng một lớp

@@code ManyOrders.java

Kết quả của `ManyOrders.java`:

@@out ManyOrders.java

Đọc như một câu: "so theo điểm, đảo lại, rồi theo tên". `Student::score` là cách viết gọn của "lấy điểm của học sinh"; bài 028 giải thích. `nullsLast` cho biết phải đặt giá trị thiếu ở đâu, thay vì để `NullPointerException` xảy ra.

## Cùng làm (We Do): bán chạy nhất

Sắp sản phẩm bán nhiều đứng trước; bằng nhau thì rẻ hơn đứng trước:

```java
products.sort(Comparator
        .____(Product::sold)
        .____()
        .____(Product::price));
```

Gợi ý: `reversed()` đảo **toàn bộ** những gì đứng trước nó. Đặt nó ở cuối thì giá sẽ ra sao?

Đáp án (`WeDo.java`):

@@code WeDo.java

@@out WeDo.java

Nếu `reversed()` nằm cuối, giá cũng bị đảo và món đắt đứng trước.

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. Hàng đợi công việc: ưu tiên cao trước; cùng mức thì việc tạo trước đứng trước. Truyền `Comparator` vào `PriorityQueue`.
2. Sắp tên theo bảng chữ cái tiếng Việt. Gợi ý: `Collator` là một `Comparator`.
3. Sắp cỡ áo theo S, M, L, XL. Gợi ý: so theo vị trí trong một danh sách.

@@code YouDo.java

@@out YouDo.java

`sorted()` mặc định so mã ký tự nên `Ánh` và `Đức` nằm cuối.

# Lỗi hay gặp

@@code Misconceptions.java

Kết quả của `Misconceptions.java`:

@@out Misconceptions.java

1. **So bằng phép trừ `a - b`.** Hai số xa nhau thì phép trừ tràn và đổi dấu, nên thứ tự sai. Dùng `Integer.compare` hoặc `comparingInt`.
2. **`TreeSet` làm mất phần tử.** Nó coi hai phần tử có kết quả so sánh bằng 0 là **trùng**. Thêm tiêu chí phụ (`thenComparing(Product::name)`) để phân biệt.
3. **Bỏ đối tượng không biết so sánh vào `TreeSet` hoặc `TreeMap`.** Lỗi chỉ hiện khi chạy.
4. **Gọi `Collections.sort` cho lớp chưa có `Comparable`.** `BrokenSort.java` bị trình biên dịch chặn; thông báo dài nhưng ý chính nằm ở dòng nói `Product` không khớp với `Comparable`:

@@out BrokenSort.java

5. **`compareTo` không nhất quán với `equals`.** Nên có `a.compareTo(b) == 0` đúng khi `a.equals(b)`; nếu không, `TreeSet` và `HashSet` sẽ cho hai kết quả khác nhau trên cùng dữ liệu.

# Tóm tắt

- Âm là trước, 0 là ngang, dương là sau.
- `Comparable` cho một thứ tự hiển nhiên; `Comparator` cho các thứ tự tùy lúc.
- Ghép bằng `comparing`, `reversed`, `thenComparing`; `reversed` đảo mọi thứ trước nó.
- Không so bằng phép trừ.
- `TreeSet` dùng phép so sánh để quyết định trùng.

Bài tiếp theo: `028-lambdas`, cú pháp `x -> ...` và `Student::score` đã dùng ở trên.
=====QUIZ
# Quiz: Comparable và Comparator

Trả lời mà không mở lại bài.

1. `compare(a, b)` trả về -5. Phần tử nào đứng trước? Số 5 có ý nghĩa gì không?
2. Chọn `Comparable` hay `Comparator`: (a) số tiền; (b) danh sách nhân viên theo lương ở báo cáo này; (c) ngày tháng.
3. Viết `Comparator` sắp sách theo năm giảm dần, cùng năm thì theo tên tăng dần.
4. Vì sao `(a, b) -> a.price() - b.price()` nguy hiểm? Viết lại.
5. `comparing(A).thenComparing(B).reversed()`: B được sắp chiều nào?
6. Thêm 5 sản phẩm vào `TreeSet` so theo giá mà chỉ còn 3. Vì sao?
7. Có học sinh thiếu tên (`null`) nên `sort` ném `NullPointerException`. Sửa thế nào?
8. `"10"` và `"9"` sắp theo chuỗi thì cái nào trước? Liên quan gì tới so phiên bản?

<details><summary>Đáp án gợi ý</summary>

1. `a`. Không, chỉ dấu là quan trọng.
2. (a) và (c) `Comparable`; (b) `Comparator`.
3. `Comparator.comparingInt(Book::year).reversed().thenComparing(Book::title)`.
4. Phép trừ có thể tràn. `Comparator.comparingInt(Product::price)`.
5. Giảm dần: `reversed` đảo cả hai tiêu chí.
6. Sản phẩm cùng giá bị coi là trùng. Thêm tiêu chí phụ.
7. `Comparator.comparing(Student::name, Comparator.nullsLast(Comparator.naturalOrder()))`.
8. `"10"` trước. So phiên bản bằng chuỗi sẽ cho `1.10` đứng trước `1.9`.

</details>
