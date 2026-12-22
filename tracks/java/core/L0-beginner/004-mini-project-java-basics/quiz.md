# Quiz: Mini-project: chương trình tính toán đơn giản

1. Chương trình `Invoice` tính gì? Kết quả 3 con số của chương trình (sách 120000, bút 15000, VAT 8%).
2. `VAT` được khai báo bằng `final double VAT = 0.08;` — lợi ích của `final` ở đây là gì?
3. Phép toán nào thực hiện trước: `*` hay `+`? Viết biểu thức tính thuế từ tổng hai mặt hàng (phải tính tổng trước).
4. `bookPrice` có phải tên biến tốt? Vì sao tốt hơn tên `a`?
5. `double total = bookPrice + penPrice;` — kiểu của biến `total` là gì?
6. Dự đoán output: `double x = 100000 * (1 - 0.2); System.out.println(x);`
7. Tìm lỗi: `double VAT = 0.08;` sau đó `VAT = 0.1;` — có vấn đề gì không? Sửa như thế nào để tránh?
8. Tìm lỗi: `double average = (10 + 20 + 25) / 3;` — biến `average` nhận giá trị nào? Sửa biểu thức thế nào để giữ phần lẻ?

<details>
<summary>Đáp án gợi ý</summary>

1. Tính tổng tiền hai mặt hàng, thuế VAT 8%, và tiền phải trả. Với sách 120000, bút 15000: tổng 135000.0, thuế 10800.0, tiền trả 145800.0.
2. `final` gán giá trị VAT, tránh đổi nhầm sau này; VAT là hằng số không thay đổi trong chương trình.
3. `*` thực hiện trước `+`. Dùng `(bookPrice + penPrice) * VAT` để tính tổng trước.
4. Có. `bookPrice` nói rõ biến lưu giá tiền sách; `a` không nói nghĩa, người đọc (và bạn sau này) khó biết.
5. `double` (tổng của hai `double` là `double`).
6. `80000.0`.
7. Có vấn đề: VAT có thể bị đổi nhầm thành 0.1. Sửa: `final double VAT = 0.08;`.
8. `18.0`, vì chia hai `int` bỏ phần lẻ. Cần ít nhất một toán hạng `double`: `(10 + 20 + 25) / 3.0` cho `18.33…`. Đáp án sai thường gặp: nghĩ khai báo `double average` là đủ.

</details>
