# Quiz: Biểu thức chính quy

Trả lời mà không mở lại bài.

1. Viết mẫu kiểm tra mã bưu chính gồm đúng 5 chữ số.
2. `text.match(/a(\d)/g)` và `text.matchAll(/a(\d)/g)` khác nhau thế nào với `'a1 a2'`?
3. Đoán kết quả: `'2026-03-01'.replace(/(\d+)-(\d+)-(\d+)/, '$3.$2')`.
4. Biến `const re = /x/g;` gọi `re.test('x')` hai lần liên tiếp. Kết quả là gì, và vì sao?
5. `/\w+/` áp lên `'phở'` cho gì? Sửa để lấy cả từ.
6. Viết hàm đổi mọi số trong chuỗi thành gấp đôi: `'2 trà 3 bánh'` thành `'4 trà 6 bánh'`.
7. Tìm lỗi: `const { year } = text.match(/(?<year>\d{4})/).groups;`.
8. Chọn cách hợp hơn cho mỗi việc: (a) kiểm tra file `.csv`; (b) đọc tham số trong URL; (c) lấy mọi mã `SP-123` trong email.

<details><summary>Đáp án gợi ý</summary>

1. `/^\d{5}$/`.
2. `match` với `g` cho `['a1', 'a2']`, mất nhóm. `matchAll` cho từng kết quả kèm nhóm.
3. `'01.03'`.
4. `true` rồi `false`: cờ `g` làm regex nhớ vị trí.
5. `'ph'`. Dùng `/\p{L}+/u`.
6. `text.replace(/\d+/g, (n) => String(Number(n) * 2))`.
7. Không khớp thì `match` trả về `null` và báo `TypeError`.
8. (a) `endsWith('.csv')`; (b) `new URL(url).searchParams`; (c) regex với `matchAll`.

</details>
