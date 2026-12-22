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
