# Quiz: Viewset và router

Trả lời mà không mở lại bài.

1. Kể năm thao tác của `ModelViewSet` cùng phương thức HTTP.
2. Vì sao dùng hai serializer khác nhau cho danh sách và chi tiết?
3. API chỉ cho đọc sản phẩm. Kế thừa lớp nào?
4. Viết khai báo cho `POST /orders/5/cancel/`.
5. `detail=True` và `detail=False` khác nhau thế nào ở đường dẫn?
6. Danh sách 50 sản phẩm chạy 102 câu truy vấn. Kiểm tra ở đâu trước?
7. Vì sao nên liệt kê `ordering_fields`?
8. `self.get_object()` làm những gì ngoài việc lấy bản ghi?

<details><summary>Đáp án gợi ý</summary>

1. `list` GET, `create` POST, `retrieve` GET một, `update` PUT / `partial_update` PATCH, `destroy` DELETE.
2. Danh sách cần nhẹ; chi tiết cần đủ. Mỗi cái lấy trước dữ liệu khác nhau.
3. `ReadOnlyModelViewSet`.
4. `@action(detail=True, methods=["post"]) def cancel(self, request, pk): ...`
5. `True` có `{pk}` trong đường dẫn; `False` thì không.
6. `get_queryset`: thiếu `select_related` hoặc `prefetch_related` cho những gì serializer dùng.
7. Để người gọi không sắp theo trường nhạy cảm và suy ra giá trị của nó.
8. Trả 404 khi không có, áp dụng bộ lọc của viewset, kiểm tra quyền trên đối tượng.

</details>
