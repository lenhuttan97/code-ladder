# Quiz: Mẫu hàm

Trả lời mà không mở lại bài.

1. Hàm nào thuần: `(x) => x * 2`, `() => Date.now()`, `(list) => list.sort()`, `(s) => console.log(s)`?
2. Vì sao hàm thuần dễ test hơn?
3. Viết biểu thức đổi `user.address.city` thành `'Hue'` mà không sửa `user`.
4. Sau thao tác bất biến, những phần không đổi có cần sao chép không? Vì sao?
5. `const f = pipe(a, b, c)`. Viết `f(x)` dưới dạng gọi lồng nhau.
6. Viết `atLeast(min)` trả về hàm dùng được trong `scores.filter(...)`.
7. `['1', '2', '3'].map(parseInt)` cho gì? Giải thích.
8. Hàm gửi email nhắc nợ đọc giờ hiện tại, lọc hóa đơn và gửi thư. Tách thế nào để test được phần lọc?
9. Vì sao không nên `memoize` một hàm gọi mạng?

<details><summary>Đáp án gợi ý</summary>

1. Chỉ hàm đầu. Hàm hai phụ thuộc giờ, hàm ba sửa tham số, hàm bốn in ra ngoài.
2. Không cần dựng môi trường: đưa đầu vào, so đầu ra.
3. `{ ...user, address: { ...user.address, city: 'Hue' } }`.
4. Không. Không ai sửa chúng nên dùng chung được.
5. `c(b(a(x)))`.
6. `const atLeast = (min) => (score) => score >= min`.
7. `[1, NaN, NaN]`: vị trí được hiểu là cơ số.
8. Hàm thuần nhận danh sách và `now`, trả các hóa đơn cần nhắc. Vỏ bên ngoài đọc giờ và gửi thư.
9. Kết quả thay đổi theo thời gian; sẽ trả dữ liệu cũ, và nhớ cả lỗi.

</details>
