# Quiz: Truy vấn ORM

Trả lời mà không mở lại bài.

1. Dòng `a = Product.objects.filter(price__lt=40)` có chạy câu SQL nào không? Khi nào thì chạy?
2. Viết truy vấn: sản phẩm giá từ 30 tới 50 **hoặc** thuộc nhóm "Bánh".
3. `aggregate` và `annotate` khác nhau thế nào? Cái nào ứng với `GROUP BY`?
4. Viết truy vấn cho mỗi nhóm kèm số sản phẩm, chỉ lấy nhóm có từ 5 sản phẩm.
5. Vì sao `p.views += 1; p.save()` làm mất lượt xem? Viết lại.
6. `Product.objects.get(name="x")` có thể ném hai lỗi nào?
7. `Category.objects.filter(products__sold__gt=10)` trả về nhóm "Đồ uống" ba lần. Vì sao?
8. Trang danh sách 100 sản phẩm kèm tên nhóm chạy 101 câu. Sửa bằng một phương thức.

<details><summary>Đáp án gợi ý</summary>

1. Không. Khi lặp, `list()`, `len()`, in ra hoặc kiểm tra đúng sai.
2. `Product.objects.filter(Q(price__gte=30, price__lte=50) | Q(category__name="Bánh"))`.
3. `aggregate` cho một kết quả của cả tập; `annotate` thêm cột cho từng hàng và ứng với `GROUP BY`.
4. `Category.objects.annotate(n=Count("products")).filter(n__gte=5)`.
5. Hai người đọc cùng giá trị cũ. `Product.objects.filter(pk=p.pk).update(views=F("views") + 1)`.
6. `DoesNotExist` và `MultipleObjectsReturned`.
7. `JOIN` tạo một hàng cho mỗi sản phẩm khớp. Thêm `.distinct()`.
8. `.select_related("category")`.

</details>
