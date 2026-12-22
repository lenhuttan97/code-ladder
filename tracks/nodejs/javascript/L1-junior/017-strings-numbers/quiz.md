# Quiz: Chuỗi và số

1. Vì sao `name.trim();` đứng một mình không có tác dụng?
2. `Number("12px")`, `parseInt("12px", 10)`, `Number("")` cho gì?
3. Làm tròn -2.5 bằng `floor`, `ceil`, `trunc`.
4. Vì sao `0.1 + 0.2 !== 0.3`? Làm gì với tiền?
5. **Đoán output.** `console.log("a-b-c".replace("-", "+"), "a-b-c".replaceAll("-", "+"));`
6. **Đoán output.** `console.log("3" * "4", "3" + 4, 3 + 4 + "5");`
7. Viết biểu thức đổi 7 thành `"007"`.
8. **Tìm lỗi.** `if (value === NaN)` không bao giờ chạy. Sửa.
9. **Tìm lỗi.** Giá `"35.000"` đổi ra 35. Vì sao?
10. `(2.345).toFixed(2) + 1` cho kiểu gì? Viết lại để cộng đúng.

<details>
<summary>Đáp án gợi ý</summary>

1. Chuỗi không sửa tại chỗ; kết quả mới bị bỏ.
2. `NaN`, `12`, `0`.
3. -3, -2, -2.
4. 0,1 không ghi chính xác được trong hệ nhị phân. Dùng số nguyên theo đơn vị nhỏ nhất.
5. `a+b-c a+b+c`.
6. `12 34 75`.
7. `String(7).padStart(3, "0")`.
8. `Number.isNaN(value)`.
9. Dấu chấm được hiểu là dấu thập phân. Xóa dấu ngăn hàng nghìn trước.
10. Chuỗi. `Math.round(2.345 * 100) / 100 + 1`.

</details>
