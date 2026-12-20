# Quiz: Hàm

1. Khai báo hàm và gọi hàm khác nhau như thế nào?
2. `return` trong hàm làm gì? Nếu hàm không có `return`, trả về gì?
3. Tham số mặc định là gì? Khi nào giá trị mặc định được dùng? (hiểu lầm)
4. Hàm mũi tên `(a, b) => a * b` khác hàm `function` khai báo thường ở điểm nào? (hiểu lầm)
5. **Đoán output.**
   ```js
   function cong(a, b) {
     return a + b;
   }
   console.log(cong(2, 3));
   ```
   Màn hình in ra gì?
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
   Màn hình in ra gì?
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
2. `return` tra về kết quả khỏi hàm. Nếu không có `return`, hàm trả về
   `undefined`.
3. Tham số mặc định là giá trị được gán trước trong khai báo (ví dụ `ten =
   "bạn"`). Nó được dùng khi gọi hàm không truyền đối số cho tham số đó. Hiểu
   lầm: nghĩ giá trị mặc định luôn dùng, bất kể có truyền đối số hay không.
4. Hàm mũi tên viết ngắn gọn hơn. Điểm khác quan trọng: hàm mũi tên khai báo
   bằng `const` phải được đặt TRƯỚC khi gọi, nếu không báo `ReferenceError`;
   còn `function` khai báo có thể gọi trước khai báo (hoisting). Hiểu lầm:
   nghĩ gọi hàm mũi tên bất cứ ở đâu được.
5. `5`.
6. `Xin chào, bạn` (dùng giá trị mặc định `"bạn"`).
7. `12`. Hàm mũi tên dùng ngoặc nhọn `{ }` nên phải tự viết `return`.
8. `undefined` (không có `return`).
9. `[Function: cong]`. `cong` (không ngoặc) in tham chiếu hàm, không gọi
   hàm. `cong(2, 3)` mới gọi và trả về `5`.
10. `ReferenceError: Cannot access 'tinh' before initialization`. Vì `tinh`
    khai báo bằng `const` và gọi trước khi khởi tạo. Sửa: dời dòng
    `const tinh = ...` lên trên dòng `console.log(tinh(2, 3))`.

</details>
