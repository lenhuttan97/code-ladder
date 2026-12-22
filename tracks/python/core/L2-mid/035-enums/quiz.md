# Quiz: Enum

Trả lời mà không mở lại bài.

1. Nêu hai lỗi mà enum phát hiện được còn chuỗi thì không.
2. `name` và `value` của `Color.RED = "#ff0000"` là gì?
3. JSON trả về `{"status": "paid"}`. Viết dòng đổi nó thành enum. Giá trị lạ thì sao?
4. `Status.PAID == "paid"` cho kết quả gì nếu `Status` kế thừa `Enum`? Nếu kế thừa `StrEnum`?
5. Vì sao không nên dùng `auto()` cho enum được lưu vào cơ sở dữ liệu?
6. Đoán kết quả của `len(list(Level))`:

   ```python
   class Level(Enum):
       LOW = 1
       BASIC = 1
       HIGH = 2
   ```

7. Người dùng có thể vừa được đọc vừa được ghi. Vì sao `Enum` thường không đủ? Dùng gì?
8. Hàm có năm nhánh `if size == ...` để tính phụ thu. Viết lại thế nào để thêm cỡ mới không phải sửa hàm?

<details><summary>Đáp án gợi ý</summary>

1. Gõ nhầm tên (`AttributeError`), và dữ liệu ngoài danh sách (`ValueError`).
2. `"RED"` và `"#ff0000"`.
3. `status = OrderStatus(data["status"])`; giá trị lạ ném `ValueError`.
4. `False`; `True`.
5. Số phụ thuộc thứ tự khai báo; chèn thêm thành viên làm dữ liệu cũ đổi nghĩa.
6. 2: `BASIC` là tên khác của `LOW`.
7. Một biến enum chỉ giữ một thành viên. Dùng `Flag`, hoặc một `set` các thành viên.
8. Đặt phụ thu vào từng thành viên, rồi hàm đọc `size.extra_price`.

</details>
