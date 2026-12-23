# Quiz: Rẽ nhánh

1. `if / else if / else` có bao nhiêu nhánh được chạy tối đa? Tại sao?
2. `switch` so sánh bằng toán tử nào? `case 5` có khớp với chuỗi `"5"` không?
3. Toán tử ba ngôi `cond ? a : b` trả về gì nếu `cond` đúng? Nếu sai?
4. Kể sáu giá trị khiến khối lệnh của `if (value)` không chạy. Chúng có tên
   chung là gì?
5. Điều gì xảy ra khi một `case` khớp nhưng không có `break`?
6. `"" ? "có" : "không"` và `"0" ? "có" : "không"` lần lượt cho
   giá trị gì?
7. Với `score = 95`, code dưới đây in ra gì? Vì sao?
   ```js
   if (score >= 60) { console.log("D"); }
   else if (score >= 90) { console.log("A"); }
   ```
8. **Đoán output.**
   ```js
   let x = 0;
   if (x = 5) console.log("chạy");
   console.log("x =", x);
   ```
   Màn hình in ra gì? Người viết muốn làm gì, và phải sửa thế nào?
9. Viết lại đoạn sau bằng một dòng dùng toán tử ba ngôi.
   ```js
   let ticketPrice;
   if (age < 6) {
     ticketPrice = 0;
   } else {
     ticketPrice = 50000;
   }
   ```
10. **Đoán output.**
    ```js
    let name = "";
    console.log(name ? name : "khách");
    ```
    Màn hình in ra gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Tối đa một nhánh. `if` chạy nếu đúng, `else if` chạy nếu trước đó sai và nó
   đúng, `else` chạy nếu tất cả sai. Chỉ một trong các nhánh được chạy.
2. `switch` so sánh bằng `===` (strict). `"5"` không khớp `5` (chuỗi khác số),
   nên chạy `default`. Đáp án sai thường gặp: nghĩ khớp.
3. Nếu `cond` đúng trả về `a`; nếu sai trả về `b`.
4. `false`, `0`, `''`, `null`, `undefined`, `NaN`. Tên chung: falsy.
5. JavaScript chạy tiếp các lệnh của `case` bên dưới dù giá trị không khớp, cho
   tới khi gặp `break` hoặc hết `switch` (fall-through). Đáp án sai thường gặp:
   nghĩ chỉ `case` khớp được chạy.
6. `"" ? "có" : "không"` → `"không"` (chuỗi rỗng falsy); `"0" ? "có" :
   "không"` → `"có"` (chuỗi không rỗng là truthy). Đáp án sai thường gặp: nghĩ
   `"0"` cũng là "không".
7. In "D". Các điều kiện kiểm tra từ trên xuống: `score >= 60` đã đúng (95 >= 60)
   nên in "D", nhánh `score >= 90` không bao giờ chạy. Đáp án sai thường gặp:
   nghĩ in "A". Cách sửa: đặt `score >= 90` trước `score >= 60`.
8. In hai dòng:
   ```text
   chạy
   x = 5
   ```
   `x = 5` là gán (không phải so sánh), gán `x` thành 5 (truthy) nên khối lệnh
   luôn chạy. Người viết muốn so sánh, phải dùng `x === 5`.
9. `const ticketPrice = age < 6 ? 0 : 50000;`. Đáp án sai thường gặp: đảo hai giá trị
   quanh dấu `:`.
10. `"khách"`. `""` là falsy, nên lấy nhánh sau `:`. Đáp án sai thường gặp: nghĩ
    in rỗng hoặc "có".

</details>
