# Quiz: Kiểu dữ liệu

1. Nêu năm kiểu cơ bản của JavaScript và hãy viết một ví dụ cho mỗi kiểu.
2. `typeof null` trả về gì? Vì sao kết quả này không phải `"null"`?
3. `null` và `undefined` khác nhau như thế nào? Phần lớn thời gian người ta
   xem chúng như thế nào?
4. `typeof 5`, `typeof "x"`, `typeof true`, `typeof NaN` lần lượt trả về gì?
5. Chuỗi có thuộc tính `.length` là số hay hàm? Bạn có gọi `"Xin chào".length()`
   không?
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
10. `NaN` thuộc kiểu gì? `typeof NaN` trả về gì?

<details>
<summary>Đáp án gợi ý</summary>

1. `string` (chuỗi, ví dụ `"Xin chào"`), `number` (số, ví dụ `5`), `boolean`
   (logic, ví dụ `true`), `null` (không có giá trị theo ý định), `undefined`
   (chưa có giá trị).
2. `typeof null` trả về `"object"`. Đây là lỗi lịch sử của JavaScript được
   giữ lại để tương thích ngược, không phải `"null"`. Đáp án sai thường gặp:
   nghĩ `typeof null` trả `"null"`.
3. `null` là giá trị "không có giá trị" do lập trình viên gán ý định;
   `undefined` là giá trị mặc định của biến đã khai báo chưa gán, hay phép
   toán không trả về giá trị rõ ràng. Phần lớn thời gian xem hai giá trị này
   tương đương nhau.
4. `number`, `string`, `boolean`, `number` (vì `NaN` vẫn thuộc kiểu `number`).
5. `.length` trên chuỗi là **số** (chiều dài), không phải hàm, nên không thể
   gọi `"Xin chào".length()`. Đáp án sai thường gặp: gọi `.length()` như hàm.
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
   kiểm tra `null` sẽ bị dẫn học. Để kiểm tra `null`, hãy so sánh trực tiếp
   `value === null`.
10. `NaN` thuộc kiểu `number` (mặc dù tên viết tắt của "not a number");
    `typeof NaN` trả về `"number"`.

</details>
