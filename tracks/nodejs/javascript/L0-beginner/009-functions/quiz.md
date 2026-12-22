# Quiz: Hàm

1. Khai báo hàm và gọi hàm khác nhau như thế nào?
2. `return` trong hàm làm gì? Nếu hàm không có `return`, trả về gì?
3. Tham số mặc định là gì? Khi nào giá trị mặc định được dùng?
4. `return a * b;` và `console.log(a * b);` trong một hàm khác nhau thế nào?
5. Viết lại hàm này thành hàm mũi tên gọn nhất có thể.
   ```js
   function cong(a, b) {
     return a + b;
   }
   ```
6. **Đoán output.**
   ```js
   function chaoMacDinh(ten = "bạn") {
     console.log("Xin chào, " + ten);
   }
   chaoMacDinh();
   ```
   Màn hình in ra gì?
7. **Đoán output.**
   ```js
   const nhan = (a, b) => { return a * b; };
   console.log(nhan(3, 4));
   ```
   Màn hình in ra gì?
8. **Đoán output.**
   ```js
   function nhan2(a, b) {
     a * b;
   }
   console.log(nhan2(3, 4));
   ```
   Màn hình in ra gì? Sửa thế nào?
9. **Đoán output.**
   ```js
   function cong(a, b) {
     return a + b;
   }
   console.log(cong);
   ```
   Màn hình in ra gì?
10. **Tìm lỗi.**
    ```js
    console.log(tinh(2, 3));
    const tinh = (a, b) => a + b;
    ```
    Node.js báo lỗi gì? Vì sao? Sửa thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Khai báo hàm dùng `function ten(...) { ... }` để định nghĩa; gọi hàm dùng
   `ten(...)` để thực thi. Hàm chỉ chạy khi được gọi.
2. `return` trả kết quả cho chỗ gọi và kết thúc hàm. Nếu không có `return`, hàm trả về
   `undefined`.
3. Tham số mặc định là giá trị được gán trước trong khai báo (ví dụ `ten =
   "bạn"`). Nó được dùng khi gọi hàm không truyền đối số cho tham số đó. Đáp
   án sai thường gặp: nghĩ giá trị mặc định luôn dùng, bất kể có truyền đối số hay không.
4. `return` đưa giá trị cho chỗ gọi, có thể gán vào biến hoặc tính tiếp.
   `console.log` chỉ in ra màn hình; hàm vẫn trả về `undefined`. Đáp án sai thường
   gặp: coi hai lệnh như nhau vì đều "thấy kết quả".
5. `const cong = (a, b) => a + b;`. Đáp án sai thường gặp:
   `(a, b) => { a + b; }`, có `{ }` mà thiếu `return` nên trả về `undefined`.
6. `Xin chào, bạn` (dùng giá trị mặc định `"bạn"`).
7. `12`. Hàm mũi tên dùng ngoặc nhọn `{ }` nên phải tự viết `return`.
8. `undefined`, vì hàm không có `return`. Sửa: `return a * b;`.
9. `[Function: cong]`. `cong` không có `()` nên hàm không chạy. `cong(2, 3)` mới gọi và trả về `5`.
10. `ReferenceError: Cannot access 'tinh' before initialization`. Vì `tinh`
    khai báo bằng `const` và gọi trước khi khởi tạo. Sửa: dời dòng
    `const tinh = ...` lên trên dòng `console.log(tinh(2, 3))`.

</details>
