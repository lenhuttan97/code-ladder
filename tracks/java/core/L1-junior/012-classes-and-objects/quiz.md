# Quiz: Lớp và đối tượng

1. Phân biệt lớp và đối tượng. Từ khóa nào tạo đối tượng?
2. Giá trị mặc định của trường kiểu `int`, `boolean`, `String` là gì?
3. Vì sao phương thức `static` không đọc được trường của đối tượng?
4. `new Pet[3]` tạo ra mấy đối tượng `Pet`?
5. **Đoán output.**
   ```java
   class Box { int size; void grow() { size++; } }
   // trong main:
   Box a = new Box();
   Box b = new Box();
   a.grow();
   a.grow();
   b.grow();
   System.out.println(a.size + " " + b.size);
   ```
6. **Đoán output.** Vẫn lớp `Box` ở trên:
   ```java
   Box a = new Box();
   Box b = a;
   b.grow();
   System.out.println(a.size);
   ```
7. **Tìm lỗi.** `Pet cat; cat.name = "Mun";` trong `main`. Trình biên dịch nói gì, sửa sao?
8. **Tìm lỗi.** `NullPointerException: Cannot invoke "String.length()" because "<local1>.name" is null`. Đọc
   thông báo: cái gì `null`, nên xem ở đâu?
9. `a == b` với hai đối tượng kiểm tra điều gì?
10. Viết lớp `Rectangle` có `width`, `height`, phương thức `area()` và `isSquare()`.

<details>
<summary>Đáp án gợi ý</summary>

1. Lớp mô tả kiểu; đối tượng là một thứ cụ thể theo mô tả đó. `new`.
2. `0`, `false`, `null`.
3. Nó thuộc về lớp, chạy khi chưa có đối tượng nào, nên không biết trường của ai.
4. Không đối tượng nào; chỉ có mảng ba ô `null`. Đáp án sai thường gặp: 3.
5. `2 1`.
6. `1`. `a` và `b` là cùng một đối tượng.
7. `variable cat might not have been initialized`. Tạo đối tượng: `Pet cat = new Pet();`.
8. Trường `name` của đối tượng trong biến cục bộ là `null`. Xem chỗ tạo đối tượng đó đã gán `name` chưa.
9. Hai biến có trỏ tới cùng một đối tượng không, không so nội dung.
10. ```java
    class Rectangle {
        double width;
        double height;

        double area() {
            return width * height;
        }

        boolean isSquare() {
            return width == height;
        }
    }
    ```

</details>
