---
title: "Phương thức mảng: cắt, tìm, sắp, nối"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/011-arrays
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/slice
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/splice
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort  # mặc định so chuỗi
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted  # bản không sửa mảng gốc
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Lấy một đoạn bằng `slice`, thêm và xóa ở giữa bằng `splice`.
- Tìm bằng `includes`, `indexOf`, `find`.
- Sắp xếp số và chuỗi tiếng Việt đúng bằng hàm so sánh.
- Nói được phương thức nào sửa mảng gốc.

# Giải thích

Bài 011 tự viết vòng lặp để tìm và đảo mảng. JavaScript có sẵn những việc này. Điều quan trọng nhất cần nhớ về mỗi phương thức: nó **sửa mảng gốc** hay **trả về mảng mới**.

| Sửa mảng gốc | Trả về thứ mới, gốc giữ nguyên |
|---|---|
| `push`, `pop`, `shift`, `unshift` | `slice`, `concat`, `join` |
| `splice`, `sort`, `reverse` | `toSpliced`, `toSorted`, `toReversed` |

## 1. `slice` và `splice`

- `slice(start, end)`: chép đoạn từ `start` tới **trước** `end`. Số âm đếm từ cuối: `slice(-2)` là hai phần tử cuối.
- `splice(start, count, ...items)`: tại `start`, xóa `count` phần tử rồi chèn `items`. Sửa mảng gốc, trả về mảng các phần tử **bị xóa**.

## 2. Tìm

- `includes(x)`: có hay không, trả về `true`/`false`.
- `indexOf(x)`: vị trí, không có thì `-1`.
- `find(fn)`: phần tử **đầu tiên** mà hàm trả về đúng, không có thì `undefined`. `findIndex(fn)` trả về vị trí.

`find` nhận một hàm: `find((n) => n > 5)`. Mảng gọi hàm này cho từng phần tử.

## 3. `sort`

Không đưa gì vào, `sort()` đổi mọi thứ thành **chuỗi** rồi so: `10` đứng trước `9`. Với số, đưa vào **hàm so sánh** `(a, b) => a - b`: âm thì `a` đứng trước, dương thì `b` đứng trước, 0 thì giữ nguyên thứ tự. Đảo thành `b - a` để giảm dần.

Chuỗi tiếng Việt: `(a, b) => a.localeCompare(b, "vi")`.

## 4. `join`

`["a", "b"].join(", ")` cho chuỗi `"a, b"`. Ngược lại là `"a, b".split(", ")`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `playlist.js`

```js
const songs = ["Mưa", "Đêm", "Suối", "Biển", "Ánh trăng"];

console.log("Hai bài đầu:", songs.slice(0, 2).join(" - "));

const removed = songs.splice(1, 2, "Gió");
console.log("Bỏ:", removed);
console.log("Còn:", songs);

console.log("Có Biển?", songs.includes("Biển"));
console.log("Bài dài:", songs.find((song) => song.length > 4));

const sorted = songs.toSorted((a, b) => a.localeCompare(b, "vi"));
console.log(sorted.join(", "));
console.log("Thứ tự gốc:", songs.join(", "));
```

Kết quả:

```text
Hai bài đầu: Mưa - Đêm
Bỏ: [ 'Đêm', 'Suối' ]
Còn: [ 'Mưa', 'Gió', 'Biển', 'Ánh trăng' ]
Có Biển? true
Bài dài: Ánh trăng
Ánh trăng, Biển, Gió, Mưa
Thứ tự gốc: Mưa, Gió, Biển, Ánh trăng
```

Vì sao viết thế này?

- `slice(0, 2)` không đụng tới `songs`; `splice(1, 2, "Gió")` thì có: tại vị trí 1, bỏ hai bài, thêm một bài.
- `find` trả về chính phần tử. Cần biết có hay không thì `includes` rõ hơn.
- `toSorted` vì còn cần thứ tự gốc để phát nhạc. `sort` sẽ làm mất nó.
- `localeCompare` với `"vi"` xếp `Ánh` vào vần A. So theo mã ký tự thì `Á` đứng sau `Z`.

## Cùng làm (We Do): `we_do_top.js`

Yêu cầu: `topScores(scores, count)` trả về `count` điểm cao nhất, giảm dần, không sửa mảng gốc. `insertAfter(items, target, value)` trả về mảng mới có `value` ngay sau `target`; không có `target` thì trả về bản sao y nguyên.

Điền các chỗ trống. Gợi ý: `indexOf` trả về gì khi không tìm thấy?

```js
function topScores(scores, count) {
  return scores.____((a, b) => ____).____(0, count);
}

function insertAfter(items, target, value) {
  const index = ____;
  if (index === ____) {
    return items.slice();
  }
  return items.toSpliced(____, ____, value);
}
```

Đáp án (`we_do_top.js`):

```js
function topScores(scores, count) {
  return scores.toSorted((a, b) => b - a).slice(0, count);
}

function insertAfter(items, target, value) {
  const index = items.indexOf(target);
  if (index === -1) {
    return items.slice();
  }
  return items.toSpliced(index + 1, 0, value);
}

const scores = [9, 10, 7, 8];
console.log(topScores(scores, 2), scores);
console.log(insertAfter(["a", "c"], "a", "b"));
console.log(insertAfter(["a", "c"], "z", "b"));
```

Kết quả:

```text
[ 10, 9 ] [ 9, 10, 7, 8 ]
[ 'a', 'b', 'c' ]
[ 'a', 'c' ]
```

Xóa 0 phần tử nghĩa là chỉ chèn. Bỏ qua kiểm tra `-1` thì `index + 1` là 0 và `value` bị chèn nhầm lên đầu.

## Tự làm (You Do)

1. **`you_do_1_remove.js`** — viết `without(items, value)` trả về mảng mới bỏ **lần xuất hiện đầu tiên** của `value`. Với `["a", "b", "a"]`, bỏ `"a"`. Kết quả: `[ 'b', 'a' ]`.
2. **`you_do_2_page.js`** — phân trang: `page(items, number, size)`, trang đầu là 1. Với 1..7, cỡ 3: trang 1, 3, 4. Kết quả: `[ 1, 2, 3 ]`, `[ 7 ]`, `[]`.
3. **`you_do_3_title.js`** — đổi `"học  lập trình"` thành `"Học Lập Trình"`: tách, viết hoa chữ đầu từng từ bằng vòng lặp, nối lại. Chú ý hai dấu cách liền nhau.

# Lỗi hay gặp

## 1. Sắp số mà không có hàm so sánh

Đoạn này không báo lỗi mà ra sai thứ tự (`wrong_sort.js`):

```js
console.log([10, 9, 1].sort());
console.log([10, 9, 1].sort((a, b) => a - b));
```

Kết quả:

```text
[ 1, 10, 9 ]
[ 1, 9, 10 ]
```

Vì sao: `"10"` đứng trước `"9"` khi so chuỗi. Cách sửa: luôn đưa hàm so sánh khi sắp số.

## 2. Hàm so sánh trả về `true`/`false`

Đoạn này không sắp gì (`wrong_compare.js`):

```js
console.log([1, 3, 2].sort((a, b) => a < b));
```

Kết quả:

```text
[ 1, 3, 2 ]
```

Vì sao: `false` thành 0 và `true` thành 1, không bao giờ có số âm. Cách sửa: `(a, b) => b - a`.

## 3. Nhầm `slice` với `splice`

Đoạn này lấy đoạn đầu mà làm mất dữ liệu gốc (`wrong_splice.js`):

```js
const items = ["a", "b", "c"];
const firstTwo = items.splice(0, 2);
console.log(firstTwo, items);
```

Kết quả:

```text
[ 'a', 'b' ] [ 'c' ]
```

Vì sao: `splice` cắt khỏi mảng gốc. Cách sửa: `items.slice(0, 2)`.

# Tóm tắt

- `slice` chép một đoạn; `splice` sửa tại chỗ và trả về phần bị xóa.
- `includes` cho có/không, `indexOf` cho vị trí, `find` cho phần tử.
- Sắp số: `(a, b) => a - b`; tiếng Việt: `localeCompare(b, "vi")`.
- `sort`, `reverse`, `splice` sửa gốc; bản `toSorted`, `toReversed`, `toSpliced` thì không.

Bài tiếp theo: `013-higher-order-functions` — `map`, `filter`, `reduce`.
