# Quiz: Kiểu dữ liệu

1. Nêu năm kiểu cơ bản của JavaScript và hãy viết một ví dụ cho mỗi kiểu.
2. `typeof null` trả về gì? Vì sao kết quả này không phải `"null"`?
3. `null` và `undefined` khác nhau ở điểm nào? Cho một ví dụ mỗi loại.
4. `typeof 5`, `typeof "x"`, `typeof true`, `typeof NaN` lần lượt trả về gì?
5. Viết lệnh in ra số ký tự của chuỗi `"Xin chào"`.
6. **Đoán output.**
   ```js
   let a = 5;
   let b = 3;
   console.log(a > b);
   console.log(typeof (a > b));
   ```
   Màn hình in ra gì?
7. **Tìm lỗi.**
   ```js
   "Xin chào".length();
   ```
   Node.js báo gì? Vì sao? Sửa thế nào?
8. **Tìm lỗi.**
   ```js
   let notSet;
   notSet.foo;
   ```
   Node.js báo gì? Vì sao? Sửa thế nào?
9. Một bạn nói: "`typeof null` trả về `"null"` nên dùng `typeof` để kiểm tra
   một giá trị có phải `null` không." Đúng hay sai? Giải thích.
10. Một bạn chạy `let x = 5;` rồi `x = "năm";`. JavaScript có báo lỗi không?
    `typeof x` trước và sau dòng thứ hai là gì?

<details>
<summary>Đáp án gợi ý</summary>

1. `string` (chuỗi, ví dụ `"Xin chào"`), `number` (số, ví dụ `5`), `boolean`
   (logic, ví dụ `true`), `null` (không có giá trị theo ý định), `undefined`
   (chưa có giá trị).
2. `typeof null` trả về `"object"`. Đây là lỗi lịch sử của JavaScript được
   giữ lại để tương thích ngược, không phải `"null"`. Đáp án sai thường gặp:
   nghĩ `typeof null` trả `"null"`.
3. Cả hai nghĩa là "không có giá trị". `null` do lập trình viên tự gán
   (`let nothing = null;`); `undefined` do JavaScript đặt khi biến chưa được gán
   (`let notSet;`).
4. `number`, `string`, `boolean`, `number` (vì `NaN` vẫn thuộc kiểu `number`).
5. `console.log("Xin chào".length);`, in `8`. Đáp án sai thường gặp: viết
   `.length()` có ngoặc như gọi hàm.
6. In hai dòng:
   ```text
   true
   boolean
   ```
   (`a > b` là `true` vì 5 lớn hơn 3; kiểu của biểu thức so sánh là `boolean`.)
7. `TypeError: "Xin chào".length is not a function`, vì `.length` là thuộc
   tính, không phải hàm. Sửa: dùng `"Xin chào".length` (bỏ ngoặc gọi).
8. `TypeError: Cannot read properties of undefined (reading 'foo')`, vì
   `notSet` chưa gán giá trị nên là `undefined`, không thể đọc thuộc tính.
   Sửa: gán giá trị cho `notSet` trước khi đọc thuộc tính.
9. Sai. `typeof null` trả `"object"`, không phải `"null"`; dùng `typeof` để
   kiểm tra `null` sẽ cho kết quả sai. Để kiểm tra `null`, hãy so sánh trực tiếp
   `value === null`.
10. Không báo lỗi. Trước là `"number"`, sau là `"string"`: kiểu đi theo giá trị,
    không đi theo tên biến.

</details>
