# Quiz: Constructor

1. Constructor khác phương thức thường ở hai điểm nào về cú pháp?
2. Khi nào `new Pet()` chạy được dù bạn không viết constructor nào? Khi nào hết chạy được?
3. `this.name = name;`: mỗi bên của dấu `=` là gì?
4. `this(...)` dùng để làm gì? Lợi ích so với chép lại code?
5. **Đoán output.**
   ```java
   class Box {
       int size;
       Box() { this(3); }
       Box(int size) { this.size = size * 2; }
   }
   // trong main:
   System.out.println(new Box().size + " " + new Box(1).size);
   ```
6. **Đoán output.**
   ```java
   class Tag {
       String text = "trống";
       Tag(String text) { text = text; }
   }
   // trong main:
   System.out.println(new Tag("mới").text);
   ```
7. **Tìm lỗi.** Lớp chỉ có `Order(int id)`. Dòng `new Order()` báo gì?
8. **Tìm lỗi.** `void Order(int id) { this.id = id; }` rồi `new Order(5)` không biên dịch được. Vì sao?
9. Vì sao nên kiểm tra dữ liệu trong constructor thay vì ở mỗi chỗ gọi `new`?
10. Viết lớp `Range(int from, int to)` từ chối `from > to`, và có `length()`.

<details>
<summary>Đáp án gợi ý</summary>

1. Tên trùng tên lớp; không có kiểu trả về.
2. Khi lớp không có constructor nào, Java tự thêm cái rỗng. Viết một constructor bất kỳ có tham số là hết.
3. Trái: trường của đối tượng đang tạo. Phải: tham số.
4. Gọi constructor khác của cùng lớp; quy tắc và giá trị mặc định nằm một chỗ.
5. `6 2`.
6. `trống`. Tham số gán cho chính nó, trường giữ giá trị ban đầu. Đáp án sai thường gặp: `mới`.
7. `constructor Order in class Order cannot be applied to given types`.
8. Có `void` nên là phương thức thường. Lớp chỉ còn constructor rỗng tự thêm, không nhận `5`.
9. Quên một chỗ là có đối tượng sai; đặt trong constructor thì không ai bỏ qua được.
10. ```java
    class Range {
        int from;
        int to;

        Range(int from, int to) {
            if (from > to) {
                throw new IllegalArgumentException("from phải nhỏ hơn hoặc bằng to");
            }
            this.from = from;
            this.to = to;
        }

        int length() {
            return to - from;
        }
    }
    ```

</details>
