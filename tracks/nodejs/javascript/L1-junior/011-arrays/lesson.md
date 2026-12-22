---
title: "Mảng: tạo, đọc, thêm, xóa, duyệt"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L0-beginner/010-project-calculator
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array  # chỉ số, length, push, pop, at
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo mảng, đọc và sửa phần tử theo vị trí.
- Thêm và xóa ở hai đầu bằng `push`, `pop`, `unshift`, `shift`.
- Duyệt mảng bằng `for...of`, và biết khi nào cần vị trí.
- Giải thích vì sao `const` vẫn cho sửa mảng, và vì sao `b = a` không phải sao chép.

# Giải thích

Máy tính ở bài 010 xử lý từng con số riêng lẻ. Lưu điểm của 30 học sinh thì không thể đặt 30 biến. **Mảng** (array) là một dãy giá trị có thứ tự, chứa trong một biến.

## 1. Tạo và đọc

```js
const scores = [8, 6, 9];
```

Mỗi phần tử có **vị trí** (index) đếm từ `0`: `scores[0]` là `8`. `scores.length` là số phần tử. Phần tử cuối là `scores[scores.length - 1]`, hoặc gọn hơn `scores.at(-1)`.

Đọc vị trí không có thì nhận `undefined`, **không** báo lỗi. Đây là khác biệt lớn với nhiều ngôn ngữ khác.

## 2. Thêm và xóa ở hai đầu

| Lệnh | Việc | Trả về |
|---|---|---|
| `push(x)` | thêm vào cuối | độ dài mới |
| `pop()` | xóa ở cuối | phần tử bị xóa |
| `unshift(x)` | thêm vào đầu | độ dài mới |
| `shift()` | xóa ở đầu | phần tử bị xóa |

Hai lệnh ở đầu phải dời mọi phần tử khác, nên chậm hơn với mảng lớn.

## 3. Duyệt

`for (const score of scores)` lấy lần lượt từng **giá trị**. Cần cả vị trí thì dùng `for (let i = 0; i < scores.length; i++)`, hoặc `scores.entries()`.

## 4. Biến giữ địa chỉ của mảng

Biến không chứa cả mảng mà chứa **tham chiếu** tới nó. Hai hệ quả:

- `const scores = [...]` cấm gán `scores` sang mảng khác, nhưng vẫn cho `scores.push(7)`.
- `const other = scores` cho hai tên cùng trỏ một mảng. Muốn bản sao: `scores.slice()` hoặc `[...scores]`.

`[1, 2] === [1, 2]` là `false`: hai mảng khác nhau, dù nội dung giống.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `queue.js`

```js
const waiting = ["An", "Bình"];
waiting.push("Chi");
console.log("Số người:", waiting.length);

const served = waiting.shift();
console.log("Phục vụ:", served);

waiting[0] = "Bảo";
console.log(waiting);
console.log("Người cuối:", waiting.at(-1));
console.log("Vị trí 9:", waiting[9]);

let position = 1;
for (const name of waiting) {
  console.log(`${position}. ${name}`);
  position++;
}
```

Kết quả:

```text
Số người: 3
Phục vụ: An
[ 'Bảo', 'Chi' ]
Người cuối: Chi
Vị trí 9: undefined
1. Bảo
2. Chi
```

Vì sao viết thế này?

- `push` ở cuối, `shift` ở đầu: đúng quy tắc hàng chờ, ai tới trước phục vụ trước.
- `shift()` trả về người vừa lấy ra, nên cất vào `served` để dùng.
- `for...of` vì ta cần tên. Số thứ tự chỉ để in nên đếm riêng, bắt đầu từ 1.
- `waiting` khai báo `const` mà vẫn thêm bớt được, vì biến không bị gán lại.

## Cùng làm (We Do): `we_do_stats.js`

Yêu cầu: viết hàm `sum(numbers)` và `max(numbers)` bằng vòng lặp. Mảng rỗng: tổng là 0, lớn nhất là `undefined`.

Điền các chỗ trống. Gợi ý: đọc `numbers[0]` của mảng rỗng cho gì?

```js
function sum(numbers) {
  let total = 0;
  for (____) {
    total += number;
  }
  return total;
}

function max(numbers) {
  let largest = ____;
  for (const number of numbers) {
    if (____) {
      largest = number;
    }
  }
  return ____;
}
```

Đáp án (`we_do_stats.js`):

```js
function sum(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total;
}

function max(numbers) {
  let largest = numbers[0];
  for (const number of numbers) {
    if (number > largest) {
      largest = number;
    }
  }
  return largest;
}

console.log(sum([3, 8, 5]), max([3, 8, 5]));
console.log(sum([]), max([]));
console.log(max([-4, -2]));
```

Kết quả:

```text
16 8
0 undefined
-2
```

Khởi tạo `largest = 0` thì mảng toàn số âm cho kết quả sai. Bắt đầu từ phần tử đầu tiên là an toàn.

## Tự làm (You Do)

1. **`you_do_1_undo.js`** — mảng thao tác `["gõ a", "gõ b", "xóa"]`. Hoàn tác thao tác cuối, in thao tác đó và số thao tác còn lại. Kết quả: `xóa`, `2`.
2. **`you_do_2_reverse.js`** — viết `reversed(items)` trả về mảng **mới** theo thứ tự ngược, mảng gốc không đổi, không dùng `reverse()`. Với `[1, 2, 3]`, in kết quả rồi in mảng gốc.
3. **`you_do_3_index_of.js`** — viết `indexOf(items, value)` trả về vị trí đầu tiên hoặc `-1`. Với `["a", "b", "a"]`, tìm `"a"` và `"z"`. Kết quả: `0`, `-1`.

# Lỗi hay gặp

## 1. Vượt cuối mảng mà không biết

Đoạn này không báo lỗi mà ra `NaN` (`wrong_off_by_one.js`):

```js
const scores = [8, 6];
let total = 0;
for (let i = 0; i <= scores.length; i++) {
  total += scores[i];
}
console.log(total);
```

Kết quả:

```text
NaN
```

Vì sao: vòng cuối đọc `scores[2]` là `undefined`, và số cộng `undefined` là `NaN`. Cách sửa: `i < scores.length`, hoặc `for...of`.

## 2. Gán không phải sao chép

Đoạn này sửa luôn bản gốc (`wrong_copy.js`):

```js
const original = [1, 2];
const copy = original;
copy.push(3);
console.log(original);
```

Kết quả:

```text
[ 1, 2, 3 ]
```

Vì sao: hai biến cùng trỏ một mảng. Cách sửa: `const copy = [...original];`.

## 3. `for...in` trên mảng

Đoạn này nối chuỗi thay vì cộng số (`wrong_for_in.js`):

```js
let total = 0;
for (const x in [5, 6]) {
  total += x;
}
console.log(total);
```

Kết quả:

```text
001
```

Vì sao: `for...in` đưa ra **vị trí** dưới dạng chuỗi `"0"`, `"1"`. Cách sửa: `for...of`.

## 4. Gán lại biến `const`

Sai (`broken_const.js`):

```js
const items = [1];
items = [1, 2];
```

Lỗi thật:

```text
TypeError: Assignment to constant variable.
```

Vì sao: `const` khóa biến. Cách sửa: `items.push(2)`, hoặc dùng `let` nếu thật sự cần trỏ sang mảng khác.

# Tóm tắt

- Vị trí từ 0; đọc ngoài khoảng cho `undefined`, không báo lỗi.
- `push`/`pop` ở cuối, `unshift`/`shift` ở đầu.
- `for...of` cho giá trị; không dùng `for...in` với mảng.
- Biến giữ tham chiếu; sao chép bằng `[...a]`.

Bài tiếp theo: `012-array-methods` — các phương thức cắt, tìm, sắp xếp.
