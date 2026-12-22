---
title: ""Bên trong engine: JIT, hidden class và thứ tự thuộc tính""
track: nodejs/javascript
level: L4
prereqs:
  - tracks/nodejs/javascript/L3-senior/045-memory-references
status: verified
scene3d: null
sources:
  - https://v8.dev/blog/fast-properties
  - https://v8.dev/docs/hidden-classes
  - https://v8.dev/blog/elements-kinds
  - https://v8.dev/blog/maglev  # compiler tiers
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô tả đường đi của một hàm từ mã nguồn tới mã máy trong V8.
2. Giải thích hidden class và vì sao thứ tự thêm thuộc tính có ý nghĩa.
3. Viết object có hình dạng ổn định, chọn `Map` khi khóa là dữ liệu.
4. Phân biệt tối ưu đáng làm với tối ưu theo tin đồn.

# Giải thích

Bài 045 nói object nằm trên heap và biến giữ tham chiếu. Bài này hỏi tiếp: khi viết `user.age`, engine tìm `age` bằng cách nào mà nhanh đến vậy, trong khi object có thể thay đổi bất cứ lúc nào?

## Nhiều tầng biên dịch

V8 dịch hàm thành bytecode rồi chạy ngay. Hàm nào chạy nhiều thì được biên dịch lại thành mã máy, qua các tầng ngày càng tối ưu hơn. Cách này gọi là **JIT** (just-in-time).

Tầng tối ưu dựa vào **phỏng đoán**: "tham số này từ trước tới giờ luôn là số". Đoán sai thì mã tối ưu bị bỏ, hàm quay về tầng dưới. Việc quay về gọi là **deoptimization**.

## Hidden class

Mỗi object có một bản mô tả hình dạng: thuộc tính nào, nằm ở ô thứ mấy. V8 gọi bản này là map; tên thường gặp là **hidden class**. Object có cùng thuộc tính, thêm theo **cùng thứ tự**, thì dùng chung một hidden class.

Tại chỗ viết `point.x`, engine nhớ: "hình dạng này thì `x` ở ô 0". Lần sau gặp đúng hình dạng đó thì lấy luôn ô 0. Chỗ nhớ đó là **inline cache**. Gặp nhiều hình dạng thì phải kiểm tra nhiều khả năng, gặp quá nhiều thì phải tra chậm.

# Ví dụ

Hai file đầu dùng hàm nội bộ của V8 (`%HaveSameMap`), chỉ có khi chạy với cờ `--allow-natives-syntax`. Dùng để quan sát, không dùng trong code thật.

## Ví dụ mẫu (I Do): khi nào hai object cùng hình dạng?

`shapes.js`:

```javascript
// Run with: node --allow-natives-syntax shapes.js
const sameShape = (a, b) => %HaveSameMap(a, b);

const lan = { name: 'Lan', age: 20 };
const minh = { name: 'Minh', age: 30 };
const swapped = { age: 40, name: 'Hoa' };

console.log('same properties, same order: ', sameShape(lan, minh));
console.log('same properties, other order:', sameShape(lan, swapped));

minh.city = 'Hue';
console.log('after adding city to one:    ', sameShape(lan, minh));
lan.city = 'Da Nang';
console.log('after adding city to both:   ', sameShape(lan, minh));

delete lan.age;
console.log('fast properties after delete:', %HasFastProperties(lan));
```

```
same properties, same order:  true
same properties, other order: false
after adding city to one:     false
after adding city to both:    true
fast properties after delete: false
```

1. `lan` và `minh` thêm `name` rồi `age`: cùng hình dạng.
2. `swapped` có đúng hai thuộc tính đó, khác thứ tự: khác hình dạng.
3. Chỉ `minh` có `city` thì hai object rẽ nhánh. Thêm `city` cho `lan` thì chúng gặp lại nhau, vì đi cùng một đường.
4. `delete` ở giữa đẩy object sang kiểu lưu như từ điển, chậm hơn khi đọc.

## Có đáng quan tâm không?

`measure.mjs` cộng `x + y` của 1000 điểm, lặp nhiều lần. Một bên mọi điểm cùng hình dạng, bên kia có 40 hình dạng:

```
one shape  : 1.7 ms
forty shapes: 10.7 ms
```

Chênh khoảng 5 lần (Node.js 22, một máy, ba lần chạy cho kết quả tương tự). Nhưng tổng cộng là một triệu lần đọc trong 10 ms. Chỉ vòng lặp rất nóng mới cảm nhận được. Một truy vấn cơ sở dữ liệu 5 ms nặng bằng nửa triệu lần đọc như vậy.

## Mảng cũng có loại

`arrays.js`:

```javascript
// Run with: node --allow-natives-syntax arrays.js
const kind = (array) => {
  const names = [];
  if (%HasSmiElements(array)) names.push('small integers');
  if (%HasDoubleElements(array)) names.push('doubles');
  if (%HasObjectElements(array)) names.push('anything');
  if (%HasHoleyElements(array)) names.push('with holes');
  return names.join(', ');
};

const numbers = [1, 2, 3];
console.log('[1, 2, 3]     ', kind(numbers));
numbers.push(4.5);
console.log('push 4.5      ', kind(numbers));
numbers.push('five');
console.log("push 'five'   ", kind(numbers));
numbers.length = 3;
console.log('back to 3 ints', kind(numbers));
console.log('new Array(3)  ', kind(new Array(3)));
```

```
[1, 2, 3]      small integers
push 4.5       doubles
push 'five'    anything
back to 3 ints anything
new Array(3)   small integers, with holes
```

Mảng chỉ đi theo một chiều: số nguyên nhỏ, số thực, rồi "bất kỳ". Bỏ phần tử lạ đi cũng không quay lại. `new Array(3)` tạo mảng có lỗ. Dùng `[]` rồi `push`, hoặc `Array.from`.

## Cùng làm (We Do): giữ hình dạng ổn định

Đoạn sau tạo ra hai hình dạng. Sửa để chỉ còn một:

```js
function createPoint(x, y, label) {
  const point = { x, y };
  if (label) point.label = label;
  return point;
}
```

Gợi ý: thuộc tính nào chưa chắc có? Có thể luôn khai báo nó không?

Đáp án (`we_do.mjs`):

```javascript
class Point {
  constructor(x, y, label = null) {
    this.x = x;
    this.y = y;
    this.label = label;
  }
}

console.log(Object.keys(new Point(1, 2)), Object.keys(new Point(1, 2, 'home')));
```

```
[ 'x', 'y', 'label' ] [ 'x', 'y', 'label' ]
```

Mọi điểm đều có `label`, đôi khi là `null`. Lý do chính để viết vậy là người đọc thấy ngay object gồm những gì. Nhanh hơn là phần thưởng thêm.

## Tự làm (You Do)

1. Dự đoán rồi kiểm tra bằng `%HaveSameMap`: `{ a: 1 }` và `{ a: 'one' }` có cùng hình dạng không?
2. Đếm từ trong văn bản. Dùng `Map` thay cho object và giải thích lý do.
3. Chạy `node --trace-deopt measure.mjs | head -20`. Tìm một dòng có ghi lý do deoptimization.

Lời giải bài 2:

`you_do.mjs`:

```javascript
// module: exercise 2.
export function countWords(words) {
  const counts = new Map();
  for (const word of words) counts.set(word, (counts.get(word) ?? 0) + 1);
  return counts;
}
```

Bài 1: thường là cùng hình dạng, vì hidden class nói về tên và vị trí. V8 có ghi thêm loại giá trị của ô nên kết quả có thể đổi theo phiên bản; hãy tin kết quả trên máy bạn.

# Lỗi hay gặp

## 1. Dùng object làm từ điển cho dữ liệu người dùng

`misconception_object_as_map.mjs`:

```javascript
const counts = {};
for (const word of ['tea', 'constructor', 'tea']) counts[word] = (counts[word] ?? 0) + 1;
console.log(counts.tea, counts.constructor);

const safe = new Map();
for (const word of ['tea', 'constructor', 'tea']) safe.set(word, (safe.get(word) ?? 0) + 1);
console.log(safe.get('tea'), safe.get('constructor'));
```

```
2 function Object() { [native code] }1
2 1
```

Vì sao: object nào cũng có sẵn `constructor` từ prototype, nên số đếm thành một chuỗi vô nghĩa. Thêm nữa, mỗi khóa mới lại tạo một hình dạng mới. Sửa: `Map` cho khóa là dữ liệu, object cho cấu trúc biết trước.

## 2. Sắp lại thuộc tính khắp dự án "cho nhanh"

Phần lớn code chạy vài lần mỗi yêu cầu. Sửa: đo bằng `--cpu-prof` trước. Chỉ xem lại hình dạng object ở vòng lặp nóng.

## 3. Kết luận từ benchmark vài dòng

Engine có thể xóa hẳn phép tính không ai dùng kết quả, hoặc chưa kịp tối ưu hàm. Sửa: làm nóng trước, dùng kết quả, chạy nhiều lần, và thử trên chương trình thật.

## 4. Học thuộc mẹo của V8 mấy năm trước

Engine đổi liên tục; nhiều lời khuyên cũ như "tránh `try/catch`" không còn đúng. Sửa: xem ngày của bài viết và đo lại trên phiên bản đang dùng.

# Tóm tắt

- Hàm chạy nhiều được biên dịch lại dựa trên phỏng đoán; đoán sai thì quay về.
- Cùng thuộc tính, cùng thứ tự thì cùng hidden class.
- Khai báo đủ thuộc tính ngay từ đầu; tránh `delete` ở chỗ nóng.
- `Map` cho khóa là dữ liệu.
- Viết cho dễ đọc trước, đo rồi mới tối ưu.

Bài tiếp theo: `049-language-evolution`, tính năng mới của ngôn ngữ tới từ đâu.
