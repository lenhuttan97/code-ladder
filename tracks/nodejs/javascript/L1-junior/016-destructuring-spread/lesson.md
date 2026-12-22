---
title: "Destructuring và spread"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/015-objects
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Destructuring
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax
  - https://developer.mozilla.org/en-US/docs/Web/API/Window/structuredClone
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tách object và mảng thành biến, có đổi tên và giá trị mặc định.
- Tách ngay tại tham số của hàm.
- Sao chép và cập nhật object, mảng bằng `...` mà không sửa bản gốc.
- Giải thích sao chép nông và khi nào nó gây lỗi.

# Giải thích

Bài 014 và 015 đã dùng `([name, score]) =>`. Bài này học đầy đủ cú pháp đó, cùng dấu `...` đi kèm. React và phần lớn code JavaScript hiện nay dùng chúng ở khắp nơi.

## 1. Tách object

```js
const { name, age } = student;
```

Lấy theo **tên** thuộc tính, thứ tự không quan trọng. Đổi tên biến bằng dấu hai chấm, giá trị mặc định bằng dấu bằng:

```js
const { name: fullName, city = "chưa rõ" } = student;
```

Mặc định chỉ dùng khi giá trị là `undefined`, không dùng cho `null`.

## 2. Tách mảng

```js
const [first, second] = scores;
const [, , third] = scores;
```

Lấy theo **vị trí**; bỏ qua bằng dấu phẩy trống. Đổi chỗ hai biến: `[a, b] = [b, a]`.

## 3. `...` gom phần còn lại

`const [head, ...rest] = items` cho `rest` là mảng các phần tử còn lại. `const { password, ...safe } = user` cho `safe` là object không có `password`. Ở tham số, `function sum(...numbers)` gom mọi đối số thành mảng.

## 4. `...` trải ra

Ở vế phải, `...` làm ngược lại:

- `[...a, ...b]` nối mảng; `[...a]` sao chép.
- `{ ...user, age: 21 }` sao chép rồi ghi đè `age`. Cái viết **sau** thắng.

## 5. Chỉ sao chép một lớp

`{ ...user }` chép từng thuộc tính. Thuộc tính là object hay mảng thì chỉ chép **tham chiếu**, hai bản vẫn dùng chung phần bên trong. Đó là **sao chép nông**. Cần bản sao độc lập hoàn toàn: `structuredClone(user)`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `profile.js`

```js
const user = { name: "Lan", age: 20, password: "bí mật", tags: ["mới"] };

const { password, ...safe } = user;
console.log(safe);

const older = { ...user, age: user.age + 1 };
console.log(user.age, older.age);

function introduce({ name, city = "chưa rõ" }) {
  return `${name} (${city})`;
}
console.log(introduce(user));

const [first, ...others] = ["An", "Bình", "Chi"];
console.log(first, others);
```

Kết quả:

```text
{ name: 'Lan', age: 20, tags: [ 'mới' ] }
20 21
Lan (chưa rõ)
An [ 'Bình', 'Chi' ]
```

Vì sao viết thế này?

- `safe` dùng để gửi ra ngoài: bỏ một trường nhạy cảm mà không phải liệt kê mọi trường còn lại.
- `older` là object mới; `user` giữ nguyên. React dựa vào điều này để biết dữ liệu đã đổi.
- `introduce` nhìn tham số là biết cần gì, và gọi hàm không phải nhớ thứ tự.

## Cùng làm (We Do): `we_do_update.js`

Yêu cầu: danh sách việc là mảng object. `finish(tasks, id)` trả về mảng **mới** trong đó việc có `id` này được đánh dấu xong. `addTask(tasks, title)` thêm việc mới ở cuối.

Điền các chỗ trống. Gợi ý: việc nào không trùng `id` thì trả về nguyên.

```js
function finish(tasks, id) {
  return tasks.map((task) => (____ ? { ____, done: true } : ____));
}

function addTask(tasks, title) {
  return [____, { id: tasks.length + 1, title, done: false }];
}
```

Đáp án (`we_do_update.js`):

```js
function finish(tasks, id) {
  return tasks.map((task) => (task.id === id ? { ...task, done: true } : task));
}

function addTask(tasks, title) {
  return [...tasks, { id: tasks.length + 1, title, done: false }];
}

const tasks = [{ id: 1, title: "Học", done: false }];
const updated = finish(addTask(tasks, "Chơi"), 1);
console.log(updated);
console.log("Gốc:", tasks.length, tasks[0].done);
```

Kết quả:

```text
[
  { id: 1, title: 'Học', done: true },
  { id: 2, title: 'Chơi', done: false }
]
Gốc: 1 false
```

Viết `{ done: true, ...task }` thì `done: false` của `task` ghi đè lại, vì nó đứng sau.

## Tự làm (You Do)

1. **`you_do_1_swap.js`** — cho `let a = 1, b = 2`, đổi chỗ trong một dòng. Kết quả: `2 1`.
2. **`you_do_2_average.js`** — viết `average(...numbers)`. Gọi `average(8, 9, 10)` và `average(...[4, 6])`. Kết quả: `9`, `5`.
3. **`you_do_3_settings.js`** — gộp cấu hình mặc định `{ theme: "light", size: 14 }` với cấu hình người dùng `{ size: 18 }`; người dùng thắng. Kết quả: `{ theme: 'light', size: 18 }`.
4. **`you_do_4_nested.js`** — `user = { name: "Lan", address: { city: "Huế", zip: "530000" } }`. Tạo bản mới với `city` là `"Vinh"`, bản gốc không đổi, `zip` vẫn còn. In thành phố của bản mới, của bản gốc, và `zip` của bản mới. Kết quả: `Vinh Huế 530000`.

# Lỗi hay gặp

## 1. Tưởng spread chép mọi lớp

Đoạn này sửa luôn bản gốc (`wrong_shallow.js`):

```js
const user = { name: "Lan", tags: ["mới"] };
const copy = { ...user };
copy.tags.push("vip");
console.log(user.tags);
```

Kết quả:

```text
[ 'mới', 'vip' ]
```

Vì sao: `copy.tags` và `user.tags` là cùng một mảng. Cách sửa: `{ ...user, tags: [...user.tags, "vip"] }`, hoặc `structuredClone(user)`.

## 2. Tách từ `undefined`

Sai (`broken_destructure_undefined.js`):

```js
function introduce({ name }) {
  return name;
}
introduce();
```

Lỗi thật:

```text
TypeError: Cannot destructure property 'name' of 'undefined' as it is undefined.
```

Vì sao: gọi mà không đưa object. Cách sửa: thêm mặc định cho cả tham số, `function introduce({ name = "khách" } = {})`.

## 3. Quên ngoặc khi hàm mũi tên trả về object

Đoạn này trả về `undefined` (`wrong_arrow_object.js`):

```js
console.log(["Lan"].map((name) => { name }));
console.log(["Lan"].map((name) => ({ name })));
```

Kết quả:

```text
[ undefined ]
[ { name: 'Lan' } ]
```

Vì sao: `{` ngay sau `=>` được hiểu là thân hàm. Cách sửa: bọc object trong ngoặc tròn.

# Tóm tắt

- Object tách theo tên, mảng tách theo vị trí; có mặc định và đổi tên.
- `...` bên trái gom phần còn lại, bên phải trải ra.
- Cập nhật không sửa gốc: `{ ...cũ, trường: mới }`; cái viết sau thắng.
- Spread chỉ chép một lớp.

Bài tiếp theo: `017-strings-numbers` — xử lý chuỗi và số.
