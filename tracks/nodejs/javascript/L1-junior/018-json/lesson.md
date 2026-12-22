---
title: "JSON: đổi dữ liệu thành chuỗi và ngược lại"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/015-objects
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify  # giá trị bị bỏ, tham số thụt lề
  - https://www.json.org/  # cú pháp JSON
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đổi object thành chuỗi JSON bằng `JSON.stringify` và đọc lại bằng `JSON.parse`.
- Phân biệt cú pháp JSON với object trong JavaScript.
- Nói được thứ gì bị mất khi đi qua JSON.
- Bắt lỗi khi chuỗi JSON hỏng.

# Giải thích

Object chỉ sống trong bộ nhớ của chương trình đang chạy. Muốn ghi ra file, gửi qua mạng hay lưu trong trình duyệt thì phải thành **chuỗi**. **JSON** là quy ước viết chuỗi đó, và gần như ngôn ngữ nào cũng đọc được.

## 1. Hai hàm

- `JSON.stringify(value)`: giá trị → chuỗi.
- `JSON.parse(text)`: chuỗi → giá trị mới.

`JSON.stringify(value, null, 2)` xuống dòng và thụt lề 2 dấu cách cho dễ đọc.

## 2. JSON chặt hơn object

| | Object trong JavaScript | JSON |
|---|---|---|
| Tên thuộc tính | có thể không có nháy | bắt buộc nháy **kép** |
| Chuỗi | nháy đơn, kép, ngược | chỉ nháy kép |
| Dấu phẩy sau phần tử cuối | được | không |
| Chú thích | được | không |
| Giá trị | mọi thứ | object, mảng, chuỗi, số, `true`, `false`, `null` |

## 3. Thứ bị mất trên đường

- Thuộc tính là `undefined` hoặc hàm: **biến mất**.
- `NaN`, `Infinity`: thành `null`.
- `Date`: thành chuỗi, và `parse` không đổi lại giúp.

Vì vậy `parse(stringify(x))` không phải lúc nào cũng trả lại đúng `x`.

## 4. Chuỗi hỏng

`JSON.parse` báo `SyntaxError` khi chuỗi sai. Dữ liệu từ ngoài thì luôn có thể sai, nên bọc trong `try`/`catch`:

```js
try {
  data = JSON.parse(text);
} catch (error) {
  data = null;
}
```

Lỗi xảy ra trong `try` thì chương trình nhảy tới `catch` thay vì dừng.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `save_settings.js`

```js
const settings = {
  theme: "dark",
  sizes: [14, 18],
  owner: null,
  draft: undefined,
  reset() {},
};

const text = JSON.stringify(settings);
console.log(text);
console.log(typeof text, text.length);

const loaded = JSON.parse(text);
loaded.theme = "light";
console.log(loaded.sizes[1] + 1, settings.theme);

console.log(JSON.stringify({ a: 1, b: [2] }, null, 2));
```

Kết quả:

```text
{"theme":"dark","sizes":[14,18],"owner":null}
string 45
19 dark
{
  "a": 1,
  "b": [
    2
  ]
}
```

Vì sao như vậy?

- `draft` và `reset` biến mất không báo gì. `owner: null` thì còn: muốn giữ ý "trống" hãy dùng `null`.
- `loaded.sizes[1] + 1` là 19: số vẫn là số.
- Đổi `loaded` không ảnh hưởng `settings`, vì `parse` tạo dữ liệu hoàn toàn mới.
- Bản thụt lề dài hơn, dùng cho file người đọc; gửi qua mạng thì dùng bản gọn.

## Cùng làm (We Do): `we_do_safe_parse.js`

Yêu cầu: `loadScores(text)` đọc chuỗi JSON là mảng số. Chuỗi hỏng, hoặc không phải mảng, thì trả về mảng rỗng.

Điền các chỗ trống. Gợi ý: `JSON.parse("5")` có báo lỗi không?

```js
function loadScores(text) {
  try {
    const data = ____;
    return ____ ? data : [];
  } ____ (error) {
    return ____;
  }
}
```

Đáp án (`we_do_safe_parse.js`):

```js
function loadScores(text) {
  try {
    const data = JSON.parse(text);
    return Array.isArray(data) ? data : [];
  } catch (error) {
    return [];
  }
}

console.log(loadScores("[8, 9]"));
console.log(loadScores("[8, 9"));
console.log(loadScores('{"a": 1}'));
```

Kết quả:

```text
[ 8, 9 ]
[]
[]
```

JSON hợp lệ chưa chắc là dữ liệu mình cần. Đọc xong phải kiểm tra **hình dạng**. `typeof []` là `"object"`, nên dùng `Array.isArray`.

## Tự làm (You Do)

1. **`you_do_1_clone.js`** — dùng JSON tạo bản sao độc lập của `{ tags: ["a"] }`, thêm `"b"` vào bản sao, in cả hai mảng. Kết quả: `[ 'a' ] [ 'a', 'b' ]`.
2. **`you_do_2_date.js`** — đưa `{ at: new Date(0) }` qua JSON một vòng, in kiểu của `at`, rồi đổi lại thành ngày và in năm UTC. Kết quả: `string`, `1970`.
3. **`you_do_3_pick.js`** — tham số thứ hai của `stringify` nhận mảng tên cần giữ. Xuất `{ name: "Lan", age: 20, password: "x" }` chỉ gồm `name` và `age`. Kết quả: `{"name":"Lan","age":20}`.

# Lỗi hay gặp

## 1. Dùng nháy đơn trong JSON

Sai (`broken_single_quotes.js`):

```js
JSON.parse("{'name': 'Lan'}");
```

Lỗi thật:

```text
SyntaxError: Expected property name or '}' in JSON at position 1
```

Vì sao: JSON chỉ nhận nháy kép. "position 1" là ký tự thứ hai, đúng chỗ dấu nháy đơn. Cách sửa: tạo chuỗi bằng `JSON.stringify`, đừng tự ghép.

## 2. `parse` thứ đã là object

Sai (`broken_parse_object.js`):

```js
JSON.parse({ name: "Lan" });
```

Lỗi thật:

```text
SyntaxError: "[object Object]" is not valid JSON
```

Vì sao: object bị đổi thành chuỗi `"[object Object]"` trước khi đọc. Cách sửa: đã là object thì dùng luôn. Thấy chữ `[object Object]` ở đâu là biết thiếu `stringify` hoặc thừa `parse`.

## 3. Dấu phẩy cuối

`JSON.parse("[1, 2,]")` báo lỗi, dù `[1, 2,]` hợp lệ trong JavaScript. Hay gặp khi sửa file `package.json` bằng tay. Cách sửa: xóa dấu phẩy sau phần tử cuối.

# Tóm tắt

- `stringify` ra chuỗi, `parse` ra dữ liệu mới.
- JSON: nháy kép, không dấu phẩy cuối, không chú thích.
- `undefined` và hàm bị bỏ, `Date` thành chuỗi.
- Dữ liệu từ ngoài: `try`/`catch`, rồi kiểm tra hình dạng.

Bài tiếp theo: `019-project-contact-book` — sổ liên lạc lưu bằng chuỗi JSON.
