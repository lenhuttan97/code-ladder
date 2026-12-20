# Quiz: Mã_nhai dự án: máy tính dòng lệnh

1. `process.argv[2]`, `[3]`, `[4]` là gì khi chạy `node calc.js 6 + 3`?
2. Tại sao đối số từ `process.argv` phải dùng `Number()` trước khi tính toán?
3. `1 / 0` trong JavaScript trả về gì? Vì sao chương trình `calc.js` vẫn phải
   kiểm tra `b === 0` trước khi chia? (hiểu lầm)
4. `Number("abc")` trả về gì? Hai phép tính với `NaN` cho kết quả gì? (hiểu lầm)
5. **Đoán output.** `node calc.js 6 + 3` in ra gì?
6. **Đoán output.** `node calc.js 10 / 0` in ra gì?
7. **Đoán output.** `node calc.js abc + 2` in ra gì?
8. **Đoán output.** `node calc.js` (không truyền đối số) in ra gì?
9. **Tìm lỗi.** Chạy `node calc.js 6 * 3` (không đặt dấu nháy quanh `*`) trong một
   thư mục có 2 tập tin `a.txt`, `b.txt` sẽ in ra gì? Giải thích tại sao.
10. **Tìm lỗi.** Một bản `calc.js` không kiểm tra `b === 0` trước khi chia, chạy
    `node calc.js 10 / 0` in ra gì? Tại sao không phải báo lỗi cú pháp? (hiểu lầm)

<details>
<summary>Đáp án gợi ý</summary>

1. `process.argv` là mảng đối số dòng lệnh. `[2]` là `"6"`, `[3]` là `"+"`,
   `[4]` là `"3"`. `[0]` là đường dẫn node, `[1]` là đường dẫn file script.
2. Tất cả đối số từ `process.argv` là **chuỗi**. Phải dùng `Number()` để ép sang
   số trước khi tính, nếu không `"6" + "3"` cho `"63"` (nối chuỗi) thay vì `9`.
3. `1 / 0` trong JS trả về `Infinity` (không báo lỗi). Vì vậy, nếu chương trình
   không tự kiểm tra `b === 0` trước khi chia, nó sẽ in `Infinity` thay vì thông
   báo lỗi. Hiểu lầm: nghĩ JavaScript báo lỗi khi chia cho 0.
4. `Number("abc")` trả về `NaN`. Bất kỳ phép tính nào với `NaN` cũng cho `NaN`.
   Hiểu lầm: nghĩ `"abc"` sẽ thành `0`.
5. `Kết quả: 9`.
6. `Lỗi: chia cho 0` (chương trình kiểm tra `b === 0` trước khi chia).
   Đáp án sai thường gặp: `Infinity` (kết quả của `10 / 0` thuần JS, không phải
   của chương trình đã kiểm tra).
7. `Lỗi: đối số không phải số` (vì `Number("abc")` là `NaN`).
8. `Lỗi: cần 3 đối số (số phép_tính số), ví dụ: node calc.js 6 + 3`
   (vì `process.argv[2]` là `undefined`).
9. Shell mở rộng `*` thành danh sách tập tin (`a.txt b.txt`), nên chương trình
   nhận `6 a.txt b.txt 3` và báo `"Lỗi: đối số không phải số"` (vì
   `Number("a.txt")` là `NaN`). Cách sửa: luôn đặt `*` trong dấu nháy,
   `node calc.js 6 '*' 3`.
10. In `Infinity` (vì `10 / 0` trong JS là `Infinity`, không báo lỗi cú pháp).
    Đây không phải lỗi cú pháp, chỉ là hiểu lầm: cần kiểm tra `b === 0` trước
    khi chia để in thông báo lỗi thay vì `Infinity`.

</details>
