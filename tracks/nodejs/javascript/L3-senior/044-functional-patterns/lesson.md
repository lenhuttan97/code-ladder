---
title: "Mẫu hàm: hàm thuần, bất biến và ghép hàm"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L1-junior/013-higher-order-functions
  - tracks/nodejs/javascript/L2-mid/021-closures
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce
  - https://react.dev/learn/updating-objects-in-state
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra hàm thuần và nói vì sao nó dễ test.
2. Cập nhật object lồng nhau mà không sửa bản gốc.
3. Ghép các hàm nhỏ bằng `pipe`, tạo hàm chuyên biệt bằng currying.
4. Tách phần tính toán khỏi phần đọc giờ, in, gọi mạng.

# Giải thích

Nhiều lỗi khó tìm có cùng một dạng: một hàm lặng lẽ sửa dữ liệu mà nơi khác đang dùng. Các mẫu trong bài này giảm bớt loại bất ngờ đó.

## Hàm thuần

Một hàm **thuần** (pure) thỏa hai điều:

1. cùng đầu vào thì luôn cùng đầu ra;
2. không làm gì khác ngoài trả kết quả: không sửa tham số, không in, không đọc đồng hồ.

Những việc ở điều 2 gọi là **tác dụng phụ**. Chương trình nào cũng cần chúng, nhưng nên gom vào một chỗ.

## Bất biến

**Bất biến** (immutable) nghĩa là không sửa giá trị cũ mà tạo giá trị mới. Ai đang giữ bản cũ thì không bị ảnh hưởng. Thêm một lợi ích: so sánh `cũ === mới` là biết có thay đổi hay không. React dựa vào đúng phép so này.

## Hàm tạo ra hàm

Nhờ closure (bài 021), một hàm có thể trả về hàm khác đã nhớ sẵn vài tham số. **Currying** là viết hàm nhiều tham số thành chuỗi hàm nhận dần từng phần.

# Ví dụ

## Ví dụ mẫu (I Do)

### Giỏ hàng bất biến

`cart.mjs`:

```javascript
export const addItem = (cart, item) => [...cart, item];

export const applyDiscount = (cart, rate) =>
  cart.map((item) => ({ ...item, price: item.price * (1 - rate) }));

export const total = (cart) => cart.reduce((sum, item) => sum + item.price, 0);
```

`demo.mjs`:

```javascript
import { addItem, applyDiscount, total } from './cart.mjs';

const empty = [];
const cart = addItem(addItem(empty, { name: 'pen', price: 5 }), { name: 'book', price: 30 });
const cheaper = applyDiscount(cart, 0.1);

console.log(total(cart), total(cheaper), empty.length);
console.log(cart === cheaper, cart[0]);
```

```
35 31.5 0
false { name: 'pen', price: 5 }
```

Mỗi thao tác trả giỏ mới. `empty` vẫn rỗng, và giá bút trong `cart` vẫn là 5 dù `cheaper` đã giảm.

### Ghép hàm

`pipe.mjs` biến tiêu đề thành đoạn đường dẫn:

```javascript
export const pipe = (...steps) => (input) => steps.reduce((value, step) => step(value), input);

const trim = (text) => text.trim();
const lower = (text) => text.toLowerCase();
const removeAccents = (text) => text.normalize('NFD').replace(/\p{Diacritic}/gu, '').replace(/đ/g, 'd');
const dashes = (text) => text.replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

export const slugify = pipe(trim, lower, removeAccents, dashes);

console.log(slugify('  Đọc Sách Mỗi Ngày! '));
```

```
doc-sach-moi-ngay
```

`pipe(f, g, h)(x)` là `h(g(f(x)))`, viết theo thứ tự đọc. Mỗi bước nhỏ, có tên, test riêng được. Chữ `đ` cần một phép thay riêng, vì `normalize('NFD')` không tách nó thành `d` cộng dấu.

### Hàm chuyên biệt

`curry.mjs`:

```javascript
const priceBetween = (low, high) => (product) => product.price >= low && product.price <= high;
const inCategory = (category) => (product) => product.category === category;
const both = (first, second) => (item) => first(item) && second(item);

const products = [
  { name: 'pen', category: 'office', price: 5 },
  { name: 'chair', category: 'office', price: 90 },
  { name: 'apple', category: 'food', price: 1 },
];

console.log(products.filter(priceBetween(1, 10)).map((p) => p.name));
console.log(products.filter(both(inCategory('office'), priceBetween(1, 10))).map((p) => p.name));
```

```
[ 'pen', 'apple' ]
[ 'pen' ]
```

`priceBetween(1, 10)` trả về một hàm nhận sản phẩm, đúng thứ `filter` cần. `both` ghép hai điều kiện thành một.

### Lõi thuần, vỏ mỏng

`core_shell.mjs`:

```javascript
// Pure core: the time comes in as an argument, the decision comes out as a value.
export function reminders(tasks, now) {
  return tasks
    .filter((task) => !task.done && task.due <= now)
    .map((task) => `Overdue: ${task.title}`);
}

// Shell: the only place that reads the clock and prints.
function main() {
  const tasks = [{ title: 'pay rent', due: 0, done: false }];
  for (const line of reminders(tasks, Date.now())) console.log(line);
}

main();
```

```
Overdue: pay rent
```

`reminders` nhận `now` thay vì tự gọi `Date.now()`. Nhờ vậy test cho nó một mốc giờ cố định, không phải giả đồng hồ.

## Cùng làm (We Do): chuyển trạng thái một việc

Bảng công việc có danh sách `tasks`. Đổi trạng thái của một việc mà không sửa bảng cũ:

```javascript
export function moveTask(board, taskId, status) {
  return {
    ____board,
    tasks: board.tasks.____((task) => (task.id === taskId ? { ____, status } : ____)),
  };
}
```

Gợi ý: những việc **không** đổi thì có cần sao chép không?

Đáp án (`weDo.mjs`):

```javascript
export function moveTask(board, taskId, status) {
  return {
    ...board,
    tasks: board.tasks.map((task) => (task.id === taskId ? { ...task, status } : task)),
  };
}

const board = { name: 'Home', tasks: [{ id: 1, status: 'todo' }, { id: 2, status: 'todo' }] };
const next = moveTask(board, 1, 'done');
console.log(next.tasks.map((task) => task.status), board.tasks[0].status);
console.log('untouched task is shared:', next.tasks[1] === board.tasks[1]);
```

```
[ 'done', 'todo' ] todo
untouched task is shared: true
```

Chỉ những object nằm trên đường tới chỗ thay đổi mới cần tạo mới. Phần còn lại dùng chung được, vì không ai sửa chúng.

## Tự làm (You Do)

1. `memoize(fn)`: nhớ kết quả của hàm thuần một tham số. Vì sao chỉ dùng được với hàm thuần?
2. `counterReducer(state, action)` trả trạng thái mới; `replay(actions)` trả **mọi** trạng thái đã qua.
3. `setIn(object, path, value)`: đặt giá trị ở sâu bên trong, chỉ sao chép các object trên đường đi.

Lời giải (`youDo.mjs`, kiểm tra bằng `functional.test.mjs`):

```javascript
/** Exercise 1: remember results of a pure function with one argument. */
export function memoize(fn) {
  const cache = new Map();
  return (key) => {
    if (!cache.has(key)) cache.set(key, fn(key));
    return cache.get(key);
  };
}

/** Exercise 2: a pure step for every action; the history costs nothing extra. */
export function counterReducer(state, action) {
  switch (action.type) {
    case 'add': return { ...state, count: state.count + action.amount };
    case 'reset': return { ...state, count: 0 };
    default: return state;
  }
}

export const replay = (actions, start = { count: 0 }) =>
  actions.reduce((states, action) => [...states, counterReducer(states.at(-1), action)], [start]);

/** Exercise 3: change a value deep inside, copy only the path to it. */
export function setIn(object, [key, ...rest], value) {
  const copy = Array.isArray(object) ? [...object] : { ...object };
  copy[key] = rest.length === 0 ? value : setIn(object?.[key] ?? {}, rest, value);
  return copy;
}
```

Bài 1: hàm đọc giờ hoặc gọi mạng có kết quả thay đổi, nhớ lại là dùng số cũ. Dùng `cache.has(key)` để nhớ được cả kết quả `undefined`. Bộ nhớ đệm này lớn mãi; bài 045 sẽ giới hạn nó.

# Lỗi hay gặp

## 1. Tưởng `...` sao chép hết

```javascript
const order = { id: 1, address: { city: 'Hue' } };
const copy = { ...order };
copy.address.city = 'Hanoi';
console.log('original:', order.address.city);

const safe = { ...order, address: { ...order.address, city: 'Da Nang' } };
console.log('original:', order.address.city, '| new:', safe.address.city);
```

```
original: Hanoi
original: Hanoi | new: Da Nang
```

Vì sao: `...` chỉ chép lớp ngoài. `address` vẫn là cùng một object.

Sửa: sao chép từng lớp trên đường tới chỗ cần đổi.

## 2. `sort` sửa mảng gốc

```javascript
const scores = [3, 1, 2];
const best = scores.sort((a, b) => b - a)[0];
console.log(best, scores);

const again = [3, 1, 2];
console.log(again.toSorted((a, b) => b - a)[0], again);
```

```
3 [ 3, 2, 1 ]
3 [ 3, 1, 2 ]
```

Vì sao: `sort`, `reverse`, `splice` sửa tại chỗ.

Sửa: `toSorted`, `toReversed`, `toSpliced` (Node.js 20 trở lên) trả mảng mới.

## 3. Đưa thẳng `parseInt` vào `map`

```javascript
console.log(['10', '10', '10'].map(parseInt));
console.log(['10', '10', '10'].map((text) => parseInt(text, 10)));
```

```
[ 10, NaN, 2 ]
[ 10, 10, 10 ]
```

Vì sao: `map` gọi hàm với ba đối số là phần tử, vị trí và mảng. `parseInt` hiểu đối số thứ hai là **cơ số**.

Sửa: bọc lại và chỉ truyền thứ cần.

## 4. Ghép quá tay

`pipe(map(prop('x')), filter(both(gt(3), not(isNil))))` ngắn, nhưng người đọc phải giải mã. Hai dòng `filter` rồi `map` với tên biến rõ ràng thường tốt hơn.

# Tóm tắt

- Hàm thuần: cùng đầu vào cùng đầu ra, không tác dụng phụ.
- Bất biến: tạo giá trị mới, sao chép dọc theo đường tới chỗ thay đổi.
- `pipe` ghép các bước nhỏ; hàm trả hàm để nhớ sẵn tham số.
- Lõi tính toán thuần, vỏ mỏng lo giờ, in ấn và mạng.
- `...` chỉ chép một lớp; `sort` sửa mảng gốc.

Bài tiếp theo: `045-memory-references`, ai đang giữ object và khi nào bộ nhớ được trả lại.
