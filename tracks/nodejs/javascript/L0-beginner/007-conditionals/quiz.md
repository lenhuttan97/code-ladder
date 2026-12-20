# Quiz: Rẽ nhánh

1. `if / else if / else` có bao nhiêu nhánh được chạy tối đa? Tại sao?
2. `switch` so sánh bằng toán tử nào? `case 5` có khớp với chuỗi `"5"` không?
3. Toán tử ba ngôi `cond ? a : b` trả về gì nếu `cond` đúng? Nếu sai?
4. `0`, `''`, `null`, `undefined`, `NaN`, `false` trong `if (...)` được coi như
   gì?
5. `switch` cần `break` sau mỗi case nếu không muốn gì? (hiểu lầm)
6. `"" ? "có" : "không"` in ra gì? `null ? "có" : "không"` in ra gì? (hiểu lầm)
7. Với `diem = 95`, code dưới đây in ra gì? Tại sao không in "A"? (hiểu lầm)
   ```js
   if (diem >= 60) { console.log("D"); }
   else if (diem >= 90) { console.log("A"); }
   ```
8. **Đoán output.**
   ```js
   let x = 0;
   if (x = 5) console.log("chay");
   console.log("x =", x);
   ```
   Màn hình in ra gì? Đây có phải lỗi cú pháp không? (hiểu lầm, tìm lỗi)
9. **Đoán output.**
   ```js
   let gio = 14;
   console.log(gio < 12 ? "sáng" : gio < 18 ? "chiều" : "tối");
   ```
   Màn hình in ra gì?
10. **Đoán output.**
    ```js
    let ten = "";
    console.log(ten ? ten : "khách");
    ```
    Màn hình in ra gì? (hiểu lầm)

<details>
<summary>Đáp án gợi ý</summary>

1. Tối đa một nhánh. `if` chạy nếu đúng, `else if` chạy nếu trước đó sai và nó
   đúng, `else` chạy nếu tất cả sai. Chỉ một trong các nhánh được chạy.
2. `switch` so sánh bằng `===` (strict). `"5"` không khớp `5` (chuỗi khác số),
   nên chạy `default`. Đáp án sai thường gặp: nghĩ khớp.
3. Nếu `cond` đúng trả về `a`; nếu sai trả về `b`.
4. Falsy (không chạy khối `if`).
5. Cần `break` để thoát; nếu không, JavaScript chạy tiếp case tiếp theo
   (fall-through). Đáp án sai thường gặp: nghĩ `break` tùy chọn.
6. `"" ? "có" : "không"` → `"không"` (chuỗi rỗng falsy); `null ? "có" :
   "không"` → `"không"` (null falsy). Đáp án sai thường gặp: nghĩ đều "có".
7. In "D". Các điều kiện kiểm tra từ trên xuống: `diem >= 60` đã đúng (95 >= 60)
   nên in "D", nhánh `diem >= 90` không bao giờ chạy. Đáp án sai thường gặp:
   nghĩ in "A". Cách sửa: đặt `diem >= 90` trước `diem >= 60`.
8. In hai dòng:
   ```text
   chay
   x = 5
   ```
   `x = 5` là gán (không phải so sánh), gán `x` thành 5 (truthy) nên khối lệnh
   luôn chạy. Đây không phải lỗi cú pháp, chỉ là hiểu lầm. Cách sửa: dùng
   `x === 5` để so sánh.
9. `"chiều"`. `14 < 12` sai, `14 < 18` đúng, trả về "chiều".
10. `"khách"`. `""` là falsy, nên lấy nhánh sau `:`. Đáp án sai thường gặp: nghĩ
    in rỗng hoặc "có".

</details>
