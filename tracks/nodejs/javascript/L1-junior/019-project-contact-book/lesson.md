---
title: "Mini-project: sổ liên lạc lưu bằng JSON"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/016-destructuring-spread
  - tracks/nodejs/javascript/L1-junior/017-strings-numbers
  - tracks/nodejs/javascript/L1-junior/018-json
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/some
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết các hàm thêm, tìm, xóa trả về danh sách mới thay vì sửa danh sách cũ.
- Làm sạch và kiểm tra dữ liệu trước khi thêm.
- Lưu toàn bộ danh bạ thành chuỗi JSON và đọc lại an toàn.
- Báo kết quả thất bại kèm lý do cho người dùng.

# Giải thích

Bài này khép lại L1, ghép các bài 015–018. Ta viết phần lõi của sổ liên lạc, chưa có giao diện. Phần này dùng lại được cho trang web, chương trình dòng lệnh hay máy chủ.

## 1. Dữ liệu

Mảng các object: `{ id: 1, name: "Lan", phone: "0901234567" }`. Có `id` riêng vì tên có thể trùng và số điện thoại có thể đổi. Số điện thoại là **chuỗi**: `Number("0901234567")` làm mất số 0 đầu.

## 2. Hàm trả về danh sách mới

`addContact(contacts, input)` không `push` vào `contacts` mà trả về mảng mới bằng spread. Chỗ gọi quyết định có nhận bản mới không, và bản cũ còn nguyên để hoàn tác.

## 3. Báo thất bại

Thêm có thể hỏng vì nhiều lý do. Hàm trả về một object có hình dạng cố định:

- được: `{ ok: true, contacts: [...] }`
- hỏng: `{ ok: false, error: "..." }`

Chỗ gọi xem `ok` trước. Nhược điểm: quên xem thì lỗi bị bỏ qua; L2 sẽ học cách ném lỗi bằng `throw`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `contact_book.js`

```js
function nextId(contacts) {
  return contacts.reduce((max, contact) => Math.max(max, contact.id), 0) + 1;
}

function addContact(contacts, { name = "", phone = "" }) {
  const cleanName = name.trim();
  const cleanPhone = phone.replaceAll(" ", "");

  if (cleanName === "") {
    return { ok: false, error: "Tên không được trống" };
  }
  if (!/^0\d{9}$/.test(cleanPhone)) {
    return { ok: false, error: `Số điện thoại không hợp lệ: ${phone}` };
  }
  if (contacts.some((contact) => contact.phone === cleanPhone)) {
    return { ok: false, error: `Số ${cleanPhone} đã có` };
  }

  const contact = { id: nextId(contacts), name: cleanName, phone: cleanPhone };
  return { ok: true, contacts: [...contacts, contact] };
}

function search(contacts, text) {
  const wanted = text.trim().toLowerCase();
  return contacts.filter(
    ({ name, phone }) => name.toLowerCase().includes(wanted) || phone.includes(wanted),
  );
}

let contacts = [];
const inputs = [
  { name: " Lan ", phone: "090 123 4567" },
  { name: "Minh", phone: "0912345678" },
  { name: "Lan Anh", phone: "0901234567" },
  { phone: "0933333333" },
  { name: "Tú", phone: "12ab" },
];

for (const input of inputs) {
  const result = addContact(contacts, input);
  if (result.ok) {
    contacts = result.contacts;
  } else {
    console.log("Từ chối:", result.error);
  }
}

console.log(contacts);
console.log("Tìm 'lan':", search(contacts, "lan").map(({ name }) => name));
console.log("Tìm '0912':", search(contacts, "0912").map(({ name }) => name));
```

Kết quả:

```text
Từ chối: Số 0901234567 đã có
Từ chối: Tên không được trống
Từ chối: Số điện thoại không hợp lệ: 12ab
[
  { id: 1, name: 'Lan', phone: '0901234567' },
  { id: 2, name: 'Minh', phone: '0912345678' }
]
Tìm 'lan': [ 'Lan' ]
Tìm '0912': [ 'Minh' ]
```

Vì sao viết thế này?

- Làm sạch **trước** khi kiểm tra trùng. Nhờ vậy `"090 123 4567"` và `"0901234567"` được coi là một số.
- `/^0\d{9}$/` là biểu thức chính quy: bắt đầu bằng 0, theo sau đúng 9 chữ số, rồi hết. `test` trả về đúng hoặc sai.
- `some` trả về `true` khi có ít nhất một phần tử thỏa, và dừng ngay ở đó.
- `nextId` lấy `id` lớn nhất cộng 1. Dùng `contacts.length + 1` thì sau khi xóa sẽ cấp trùng.
- `{ name = "", phone = "" }`: thiếu trường thì vẫn đi vào phần kiểm tra thay vì báo lỗi khó hiểu.

## Cùng làm (We Do): `we_do_storage.js`

Yêu cầu: `removeContact(contacts, id)` trả về danh sách mới không có người đó. `save(contacts)` trả về chuỗi JSON. `load(text)` đọc lại; chuỗi hỏng hoặc không phải mảng thì trả về danh sách rỗng.

Điền các chỗ trống. Gợi ý: xóa một người là **giữ** những ai?

```js
function removeContact(contacts, id) {
  return contacts.____((contact) => ____);
}

function save(contacts) {
  return ____;
}

function load(text) {
  try {
    const data = ____;
    return ____ ? data : [];
  } catch (error) {
    return [];
  }
}
```

Đáp án (`we_do_storage.js`):

```js
function removeContact(contacts, id) {
  return contacts.filter((contact) => contact.id !== id);
}

function save(contacts) {
  return JSON.stringify(contacts);
}

function load(text) {
  try {
    const data = JSON.parse(text);
    return Array.isArray(data) ? data : [];
  } catch (error) {
    return [];
  }
}

const contacts = [
  { id: 1, name: "Lan", phone: "0901234567" },
  { id: 2, name: "Minh", phone: "0912345678" },
];
const text = save(removeContact(contacts, 1));
console.log(text);
console.log(load(text)[0].name, load("hỏng").length, contacts.length);
```

Kết quả:

```text
[{"id":2,"name":"Minh","phone":"0912345678"}]
Minh 0 2
```

`contacts` gốc vẫn có 2 người. `load` nuốt lỗi và trả về rỗng; trong ứng dụng thật, nên báo cho người dùng trước khi họ lưu đè lên file hỏng.

## Tự làm (You Do)

1. **`you_do_1_update.js`** — viết `updatePhone(contacts, id, phone)` trả về danh sách mới, các người khác giữ nguyên. Đổi số người 1 thành `0999999999`, in số mới và số trong danh sách gốc. Kết quả: `0999999999 0901234567`.
2. **`you_do_2_sorted.js`** — viết `list(contacts)` trả về các dòng `Tên: số` xếp theo tên tiếng Việt, không sửa danh sách gốc. Với Minh, Đức, An. Kết quả: `An`, `Đức`, `Minh` theo thứ tự đó, mỗi người một dòng kèm số.
3. **`you_do_3_import.js`** — viết `merge(current, imported)`: thêm những người có số chưa tồn tại, cấp `id` mới. Hiện có Lan `0901234567`; nhập vào Lan `0901234567` và Tú `0922222222`. In số người và `id` của Tú. Kết quả: `2 2`.

# Lỗi hay gặp

## 1. Cấp `id` theo độ dài mảng

Đoạn này tạo hai người cùng `id` (`wrong_id.js`):

```js
let contacts = [{ id: 1 }, { id: 2 }, { id: 3 }];
contacts = contacts.filter((contact) => contact.id !== 1);
contacts = [...contacts, { id: contacts.length + 1 }];
console.log(contacts.map((contact) => contact.id));
```

Kết quả:

```text
[ 2, 3, 3 ]
```

Vì sao: xóa xong còn 2 người, 2 + 1 là 3, đã có rồi. Cách sửa: lấy `id` lớn nhất cộng 1.

## 2. Quên nhận danh sách mới

Đoạn này thêm mà như không (`wrong_not_assigned.js`):

```js
function add(items, item) {
  return [...items, item];
}
const contacts = [];
add(contacts, "Lan");
console.log(contacts.length);
```

Kết quả:

```text
0
```

Vì sao: hàm không sửa danh sách cũ, kết quả bị bỏ. Cách sửa: `contacts = add(contacts, "Lan")`, khai báo bằng `let`.

## 3. Tìm bằng `find` rồi sửa trực tiếp

`contacts.find((c) => c.id === 1).phone = "..."` sửa luôn object trong danh sách gốc, bỏ qua mọi kiểm tra; và báo lỗi khi không tìm thấy. Cách sửa: viết hàm cập nhật bằng `map` như bài tự làm 1.

# Tóm tắt

- Làm sạch, kiểm tra, rồi mới thêm.
- Hàm trả về danh sách mới: spread để thêm, `filter` để xóa, `map` để sửa.
- `id` là lớn nhất cộng 1; số điện thoại là chuỗi.
- Kết quả có hình dạng cố định `{ ok, ... }`; đọc JSON thì phòng chuỗi hỏng.

Đây là bài cuối L1. L2 bắt đầu với `020-scope-hoisting`. Muốn chạy JavaScript ngoài trình duyệt với file và mạng: track `nodejs/core`.
