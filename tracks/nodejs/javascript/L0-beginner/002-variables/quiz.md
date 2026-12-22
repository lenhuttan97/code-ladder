# Quiz: Biến let và const

1. `let` khác `const` thế nào? Khi nào dùng `let`, khi nào dùng `const`?
2. Vì sao nên tránh dùng `var` trong JavaScript hiện đại?
3. Tên biến hợp lệ phải tuân theo ba quy tắc gì? `camelCase` là gì, hãy ví
   dụ hai tên biến theo quy ước này.
4. `name` và `Name` là cùng một biến không? Vì sao?
5. Biến `age` đang là `5`. Dòng `age = age + 1` chạy từng bước như thế nào? Dấu `=` có phải là dấu "bằng
   nhau" trong toán học không?
6. **Đoán output.**
   ```js
   let x = 5;
   x = x + 1;
   console.log(x);
   ```
   Màn hình in ra gì?
7. **Tìm lỗi.**
   ```js
   const y = 1;
   const y = 2;
   ```
   Node.js báo gì? Vì sao? Sửa thế nào?
8. **Tìm lỗi.**
   ```js
   console.log(z);
   let z = 5;
   ```
   Node.js báo gì? Vì sao? Sửa thế nào?
9. Một bạn nói: "`const x = 5; x = 6;` là hợp lệ vì `const` chỉ là tên khác
   của `let`." Đúng hay sai? Giải thích.
10. Viết hai tên biến hợp lệ và hai tên biến không hợp lệ, giải thích lý do
    mỗi trường hợp không hợp lệ.

<details>
<summary>Đáp án gợi ý</summary>

1. `let` cho phép gán lại giá trị nhiều lần; `const` gán một lần, giá trị không
   được thay đổi sau đó. Viết `const` trước, chỉ đổi sang `let` khi cần
   gán lại (biến đếm, tổng cộng dồn).
2. `var` là cách khai báo cũ (trước 2015) có đặc điểm gây nhầm lẫn: cho phép
   khai báo lại cùng tên không báo lỗi, phạm vi hoạt động lạ. JavaScript hiện
   đại dùng `let` và `const`.
3. Tên biến chứa chữ cái, chữ số, `$`, `_`; không bắt đầu bằng chữ số; không
   trùng từ khóa (`let`, `const`, `if`, `for`...). `camelCase`: chữ đầu viết
   thường, từ sau viết hoa đầu, ví dụ `petName`, `birthYear`.
4. Không. JavaScript phân biệt hoa thường, nên `name`, `Name`, `NAME` là ba
   biến khác nhau.
5. Không phải dấu bằng toán học. Dấu `=` là mệnh lệnh gán: Node.js đọc giá trị
   cũ của `age` (5), cộng 1 thành 6, rồi gán 6 lại cho `age`.
6. `6`.
7. `SyntaxError: Identifier 'y' has already been declared`, vì một tên chỉ
   được khai báo một lần. Sửa: đổi tên biến thứ hai; hoặc nếu muốn đổi giá trị,
   khai báo `let y = 1;` rồi viết `y = 2;`. Đáp án sai thường gặp: chỉ đổi
   `const` thứ hai thành `let`, vẫn báo đúng lỗi này.
8. `ReferenceError: Cannot access 'z' before initialization`, vì dòng
   `let z = 5;` chưa chạy tới nên `z` chưa dùng được. Sửa: khai báo `let z = 5;` trước `console.log(z)`.
9. Sai. `const` không cho phép gán lại; `x = 6;` báo
   `TypeError: Assignment to constant variable.`. `const` khác
   `let`.
10. Hợp lệ: `petName`, `birthYear` (chứa chữ, không bắt đầu bằng số, không
    trùng từ khóa). Không hợp lệ: `2nd` (bắt đầu bằng số), `let` (trùng từ
    khóa). Lý do mỗi trường hợp như trên.

</details>
