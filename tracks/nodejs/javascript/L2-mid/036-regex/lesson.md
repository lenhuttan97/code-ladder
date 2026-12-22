---
title: "Biểu thức chính quy trong JavaScript"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L1-junior/017-strings-numbers
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/lastIndex
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Unicode_character_class_escape
video:
  youtube: null
  tiktok: null
---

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

```javascript
const text = 'Đơn DH-1024 giao 2026-03-01, đơn DH-7 giao 2026-04-15.';

console.log(/DH-\d+/.test(text));
console.log(text.match(/DH-\d+/)[0]);
console.log(text.match(/DH-\d+/g));
console.log(text.replace(/(\d{4})-(\d{2})-(\d{2})/g, '$3/$2/$1'));
```

Kết quả của `demo.mjs`:

```
true
DH-1024
[ 'DH-1024', 'DH-7' ]
Đơn DH-1024 giao 01/03/2026, đơn DH-7 giao 15/04/2026.
```

Trong chuỗi thay thế, `$1`, `$2`, `$3` là nội dung của từng nhóm.

### Nhóm có tên

```javascript
const LOG_LINE = /^(?<time>\d{2}:\d{2}:\d{2}) (?<level>INFO|WARN|ERROR) (?<message>.+)$/;

for (const line of ['08:15:02 ERROR cannot connect', 'not a log line']) {
  const match = line.match(LOG_LINE);
  if (match === null) {
    console.log(`skip: ${line}`);
    continue;
  }
  const { time, level, message } = match.groups;
  console.log({ time, level, message });
}

const text = 'trà: 30000, bánh: 45000';
for (const { groups } of text.matchAll(/(?<name>\p{L}+): (?<price>\d+)/gu)) {
  console.log(groups.name, Number(groups.price) * 2);
}
```

Kết quả của `named_groups.mjs`:

```
{ time: '08:15:02', level: 'ERROR', message: 'cannot connect' }
skip: not a log line
trà 60000
bánh 90000
```

- `^` và `$` đòi **cả dòng** phải đúng dạng.
- Không khớp thì `match` trả về `null`. Luôn kiểm tra trước khi đọc `.groups`.
- `\p{L}+` khớp được `trà` và `bánh`; `\w+` thì không.

### Thay bằng một hàm

```javascript
const template = 'Chào {name}, bạn có {count} tin nhắn. {unknown}';
const values = { name: 'Lan', count: 3 };

console.log(template.replace(/\{(\w+)\}/g, (whole, key) => values[key] ?? whole));
```

Kết quả của `replace_function.mjs`:

```
Chào Lan, bạn có 3 tin nhắn. {unknown}
```

Hàm nhận cả đoạn khớp, rồi từng nhóm. Biến không biết thì trả lại nguyên văn, để người viết mẫu nhìn thấy chỗ thiếu.

## Cùng làm (We Do): số điện thoại

Bắt đầu bằng 0, đúng 10 chữ số, không có gì khác:

```js
const PHONE = /____0\d____/;
```

Gợi ý: sau số 0 còn mấy chữ số? Ký hiệu nào từ chối `'0901234567x'`?

Đáp án (`we_do.mjs`):

```javascript
const PHONE = /^0\d{9}$/;

console.log(['0901234567', '090123456', '0901234567x', ' 0901234567'].map((text) => PHONE.test(text)));
```

```
[ true, false, false, false ]
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `hashtags(text)`: lấy các nhãn sau `#`, kể cả nhãn tiếng Việt.
2. `maskCard(text)`: che số thẻ 16 chữ số, chừa 4 số cuối.
3. `camelToSnake(name)`: `'createdAt'` thành `'created_at'`.
4. `parseDuration(text)`: `'1h30m'` thành 90. Mẫu gồm toàn phần tùy chọn cũng khớp chuỗi rỗng, nên phải kiểm tra riêng.

```javascript
// module: solutions for the exercises
export const hashtags = (text) => Array.from(text.matchAll(/#([\p{L}\p{N}_]+)/gu), ([, tag]) => tag);

export const maskCard = (text) => text.replace(/\b(?:\d{4}[ -]?){3}(\d{4})\b/g, '**** **** **** $1');

export const camelToSnake = (name) => name.replace(/[A-Z]/g, (letter) => `_${letter.toLowerCase()}`);

export function parseDuration(text) {
  const match = text.match(/^(?:(?<hours>\d+)h)?(?:(?<minutes>\d+)m)?$/);
  if (match === null || text === '') {
    throw new TypeError(`bad duration: "${text}"`);
  }
  const { hours = 0, minutes = 0 } = match.groups;
  return Number(hours) * 60 + Number(minutes);
}
```

## Khi nào không cần regex

`startsWith`, `endsWith`, `includes`, `split` rõ hơn khi nội dung cố định. JSON, URL, HTML thì dùng `JSON.parse`, `new URL(...)`, thư viện đọc HTML. Kiểm tra email bằng regex chỉ nên ở mức "có `@` và có dấu chấm"; cách chắc chắn duy nhất là gửi thư xác nhận.

# Lỗi hay gặp

```javascript
console.log('no anchors:', /\d{4}/.test('abc12345'), /^\d{4}$/.test('abc12345'));

const digits = /\d/g;
console.log('test with g remembers:', digits.test('a1'), digits.test('a1'));

console.log('greedy:', '<b>một</b><b>hai</b>'.match(/<b>.*<\/b>/)[0], '| lazy:', '<b>một</b><b>hai</b>'.match(/<b>.*?<\/b>/)[0]);

console.log('\\w and Vietnamese:', 'tiếng'.match(/\w+/)[0], '| \\p{L}:', 'tiếng'.match(/\p{L}+/u)[0]);

console.log('replace without g:', 'a-b-c'.replace(/-/, '+'), '| with g:', 'a-b-c'.replace(/-/g, '+'));

try {
  'no digits'.match(/\d+/)[0];
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
```

Kết quả của `misconceptions.mjs`:

```
no anchors: true false
test with g remembers: true false
greedy: <b>một</b><b>hai</b> | lazy: <b>một</b>
\w and Vietnamese: ti | \p{L}: tiếng
replace without g: a+b-c | with g: a+b+c
TypeError: Cannot read properties of null (reading '0')
```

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
