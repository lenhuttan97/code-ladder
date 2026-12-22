# Quiz: Enum

1. Dùng chuỗi cho trạng thái đơn hàng có rủi ro gì? Enum loại bỏ nó lúc nào?
2. Vì sao so enum bằng `==` được, còn chuỗi thì phải `equals`?
3. Vì sao bỏ `default` trong `switch` trên enum lại có lợi?
4. `values()`, `name()`, `valueOf()` làm gì?
5. **Đoán output.**
   ```java
   enum Coin {
       SMALL(1), BIG(5);
       final int value;
       Coin(int value) { this.value = value; }
   }
   // trong main:
   int sum = 0;
   for (Coin c : Coin.values()) sum += c.value;
   System.out.println(sum + " " + Coin.BIG);
   ```
6. **Tìm lỗi.** `new Size("nhỏ", 0)` ở `main` báo lỗi. Vì sao enum cấm `new`?
7. **Tìm lỗi.** `Color.valueOf("red")` dừng chương trình dù có `RED`.
8. **Tìm lỗi.** Cơ sở dữ liệu lưu số `1` cho trạng thái; sau bản cập nhật, mọi đơn hiện sai. Bạn nghi điều gì?
9. Khi nào **không** nên dùng enum?
10. Viết enum `Role` với `ADMIN`, `EDITOR`, `VIEWER` và `canEdit()`.

<details>
<summary>Đáp án gợi ý</summary>

1. Gõ sai hay khác hoa thường vẫn chạy. Enum báo ngay lúc biên dịch.
2. Mỗi giá trị enum chỉ có một đối tượng; hai chuỗi giống nhau có thể là hai đối tượng.
3. Thêm giá trị mới thì trình biên dịch chỉ ra mọi `switch` chưa xử lý.
4. Mảng mọi giá trị; tên dạng chuỗi; đổi chuỗi thành giá trị.
5. `6 BIG`.
6. Tập giá trị phải cố định, chỉ Java tạo chúng một lần.
7. `valueOf` phân biệt hoa thường. Đổi sang chữ hoa trước.
8. Đã lưu `ordinal()` rồi có người chèn hoặc đổi thứ tự giá trị. Lưu `name()`.
9. Khi tập giá trị thay đổi trong lúc chạy, ví dụ danh mục sản phẩm do người dùng tạo.
10. ```java
    enum Role {
        ADMIN, EDITOR, VIEWER;

        boolean canEdit() {
            return this != VIEWER;
        }
    }
    ```

</details>
