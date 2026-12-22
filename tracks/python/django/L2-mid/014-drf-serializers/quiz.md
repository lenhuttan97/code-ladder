# Quiz: DRF serializer

Trả lời mà không mở lại bài.

1. Hai chiều làm việc của serializer là gì?
2. `cost` phải được nhân viên nhập nhưng không hiện cho khách. Nêu một cách làm.
3. Viết quy tắc "tên không được chứa chữ số" cho trường `name`.
4. `PATCH {"price": 10}` lách được quy tắc giá giảm thấp hơn giá gốc. Lỗi nằm ở đâu?
5. Muốn JSON có `"category": "Bánh"` thay vì `"category": 3`. Dùng trường nào?
6. Client nên dựa vào câu chữ hay mã của lỗi? Vì sao?
7. Tạo nhóm kèm 5 sản phẩm, sản phẩm thứ 4 bị trùng tên. Làm sao để không còn lại nhóm trống?
8. `depth = 2` tiện ở đâu, nguy hiểm ở đâu?

<details><summary>Đáp án gợi ý</summary>

1. Model thành dữ liệu để trả ra; dữ liệu nhận vào được kiểm tra rồi thành model.
2. `write_only=True`, hoặc một serializer riêng cho nhân viên.
3. `def validate_name(self, value):` kiểm tra rồi `raise serializers.ValidationError(...)`, cuối cùng `return value`.
4. `validate` chỉ nhìn `data`; phải lấy phần thiếu từ `self.instance`.
5. `SlugRelatedField(slug_field="name", ...)`.
6. Mã: câu chữ thay đổi theo ngôn ngữ và phiên bản.
7. Bọc `create` trong `transaction.atomic`.
8. Đỡ viết serializer con, nhưng lộ mọi trường của model liên quan và dễ gây N+1.

</details>
