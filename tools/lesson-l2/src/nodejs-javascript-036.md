title: Biểu thức chính quy trong JavaScript
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/lastIndex
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Unicode_character_class_escape

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc và viết mẫu có lớp ký tự, số lần lặp, neo và nhóm.
2. Chọn đúng giữa `test`, `match`, `matchAll`, `replace`.
3. Trích dữ liệu bằng nhóm có tên và xử lý khi không khớp.
4. Viết mẫu khớp được chữ tiếng Việt có dấu.

# Giải thích

Bài 017 tìm chuỗi bằng `includes`, `split`, `slice`. Chúng tìm **nội dung cố định**. "Có mã đơn dạng `DH-` rồi vài chữ số không?" là câu hỏi về **hình dạng**, và đó là việc của biểu thức chính quy (regex).

Regex viết giữa hai dấu gạch chéo, cờ đứng sau: `/DH-\d+/g`.

| Viết | Khớp với |
|---|---|
| `\d` `\w` `\s` | chữ số; chữ cái **không dấu**, số, `_`; khoảng trắng |
| `.` | mọi ký tự trừ xuống dòng |
| `[abc]` `[^abc]` | một trong các ký tự; ký tự khác |
| `+` `*` `?` `{4}` | một lần trở lên; không lần nào trở lên; có hoặc không; đúng 4 |
| `^` `$` | đầu chuỗi; cuối chuỗi |
| `(...)` `(?<ten>...)` | nhóm; nhóm có tên |
| `\p{L}` (cần cờ `u`) | chữ cái của mọi ngôn ngữ, gồm chữ có dấu |

Cờ hay dùng: `g` tìm mọi chỗ, `i` không phân biệt hoa thường, `u` hiểu Unicode đầy đủ.

| Phương thức | Trả về |
|---|---|
| `regex.test(text)` | `true` hoặc `false` |
| `text.match(regex)` | kết quả đầu tiên kèm nhóm, hoặc `null`; có `g` thì là mảng các đoạn khớp |
| `text.matchAll(regex)` | mọi kết quả **kèm nhóm**; bắt buộc có `g` |
| `text.replace(regex, thay)` | chuỗi mới |

# Ví dụ

## Ví dụ mẫu (I Do)

### Tìm và đổi dạng

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

Trong chuỗi thay thế, `$1`, `$2`, `$3` là nội dung của từng nhóm.

### Nhóm có tên

@@code named_groups.mjs

Kết quả của `named_groups.mjs`:

@@out named_groups.mjs

- `^` và `$` đòi **cả dòng** phải đúng dạng.
- Không khớp thì `match` trả về `null`. Luôn kiểm tra trước khi đọc `.groups`.
- `\p{L}+` khớp được `trà` và `bánh`; `\w+` thì không.

### Thay bằng một hàm

@@code replace_function.mjs

Kết quả của `replace_function.mjs`:

@@out replace_function.mjs

Hàm nhận cả đoạn khớp, rồi từng nhóm. Biến không biết thì trả lại nguyên văn, để người viết mẫu nhìn thấy chỗ thiếu.

## Cùng làm (We Do): số điện thoại

Bắt đầu bằng 0, đúng 10 chữ số, không có gì khác:

```js
const PHONE = /____0\d____/;
```

Gợi ý: sau số 0 còn mấy chữ số? Ký hiệu nào từ chối `'0901234567x'`?

Đáp án (`we_do.mjs`):

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `hashtags(text)`: lấy các nhãn sau `#`, kể cả nhãn tiếng Việt.
2. `maskCard(text)`: che số thẻ 16 chữ số, chừa 4 số cuối.
3. `camelToSnake(name)`: `'createdAt'` thành `'created_at'`.
4. `parseDuration(text)`: `'1h30m'` thành 90. Mẫu gồm toàn phần tùy chọn cũng khớp chuỗi rỗng, nên phải kiểm tra riêng.

@@code you_do.mjs

## Khi nào không cần regex

`startsWith`, `endsWith`, `includes`, `split` rõ hơn khi nội dung cố định. JSON, URL, HTML thì dùng `JSON.parse`, `new URL(...)`, thư viện đọc HTML. Kiểm tra email bằng regex chỉ nên ở mức "có `@` và có dấu chấm"; cách chắc chắn duy nhất là gửi thư xác nhận.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Quên `^` và `$` khi kiểm tra dữ liệu.** Mẫu chỉ cần khớp ở đâu đó là qua.
2. **Dùng lại regex có cờ `g` với `test`.** Nó nhớ vị trí lần trước (`lastIndex`), nên cùng một chuỗi lúc đúng lúc sai. Bỏ cờ `g` khi chỉ cần `test`.
3. **Tham lam.** `.*` lấy nhiều nhất có thể. Dùng `.*?` hoặc `[^<]*`.
4. **`\w` với tiếng Việt.** Nó dừng ở chữ có dấu đầu tiên. Dùng `\p{L}` với cờ `u`.
5. **`replace` thiếu `g`** chỉ thay chỗ đầu tiên. Với chuỗi cố định, `replaceAll('-', '+')` rõ hơn.
6. **Đọc `[0]` khi không khớp.** `match` trả về `null`.

# Tóm tắt

- `test` để hỏi có hay không, `matchAll` để lấy mọi kết quả kèm nhóm, `replace` để đổi.
- Kiểm tra dữ liệu nhập thì phải có `^` và `$`.
- Nhóm có tên làm code dễ đọc.
- Chữ tiếng Việt: `\p{L}` với cờ `u`.
- Luôn nghĩ tới trường hợp `null`.

Bài tiếp theo: `037-date-intl`, ngày giờ, múi giờ và cách hiển thị theo từng nước.
=====QUIZ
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
