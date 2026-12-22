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
