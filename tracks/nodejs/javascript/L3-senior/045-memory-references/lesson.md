---
title: "Tham chiếu và bộ nhớ: ai đang giữ object này?"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L2-mid/034-map-set
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management
  - https://developer.mozilla.org/en-US/docs/Web/API/Window/structuredClone
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap
  - https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đoán đúng khi nào hàm sửa được object của người gọi.
2. Chọn giữa sao chép nông, `structuredClone` và JSON.
3. Giải thích khi nào bộ nhớ của một object được trả lại.
4. Nhận ra và sửa rò rỉ bộ nhớ do `Map` hoặc listener.

# Giải thích

Bài 044 tránh sửa dữ liệu dùng chung. Bài này nhìn xuống bên dưới: "dùng chung" nghĩa là gì?

## Biến giữ địa chỉ

Với số, chuỗi, boolean, biến giữ **chính giá trị**. Với object, mảng, hàm, biến giữ một **tham chiếu**: địa chỉ của object trong bộ nhớ. Gán `b = a` là chép địa chỉ, nên có hai tên cho một object.

Gọi hàm cũng vậy: hàm nhận bản sao của địa chỉ. Vì thế hàm **sửa** được object bên trong, nhưng **gán lại** tham số thì chỉ đổi bản sao của nó.

`===` trên object so địa chỉ, không so nội dung.

## Bộ nhớ được trả lại khi nào?

**Garbage collector** (GC, bộ dọn rác) thu hồi object **không còn ai đi tới được**. Điểm xuất phát là biến toàn cục và các hàm đang chạy; từ đó đi theo mọi tham chiếu. Còn một đường tới object thì nó còn sống.

Bạn không ra lệnh cho GC. Việc của bạn là bỏ các tham chiếu không cần nữa.

## Rò rỉ bộ nhớ

**Rò rỉ** (memory leak) trong JavaScript là vẫn giữ đường tới thứ đã hết cần. Hai thủ phạm quen thuộc: `Map` làm bộ nhớ đệm mà không bao giờ xóa, và listener đăng ký mà không gỡ.

# Ví dụ

## Ví dụ mẫu (I Do)

### Sửa và gán lại

```javascript
function rename(user) {
  user.name = 'Minh';
}

function replace(user) {
  user = { name: 'An' };
}

const user = { name: 'Lan' };
rename(user);
console.log(user.name);
replace(user);
console.log(user.name);

const a = { n: 1 };
const b = a;
console.log(a === b, a === { n: 1 });
```

```
Minh
Minh
true false
```

`rename` đi theo địa chỉ tới object và sửa nó. `replace` chỉ cho biến `user` **của riêng nó** trỏ sang object khác. Dòng cuối: `a === b` là cùng địa chỉ, còn hai object cùng nội dung thì khác địa chỉ.

### Ba cách sao chép

```javascript
const order = {
  created: new Date('2026-12-01T00:00:00Z'),
  tags: new Set(['new']),
  note: undefined,
  items: [{ name: 'pen' }],
};
order.self = order;

const shallow = { ...order };
const deep = structuredClone(order);
deep.items[0].name = 'book';

console.log('shallow shares items:', shallow.items === order.items);
console.log('deep:', order.items[0].name, deep.created instanceof Date, deep.tags.has('new'), deep.self === deep);

delete order.self;
const viaJson = JSON.parse(JSON.stringify(order));
console.log('JSON:', typeof viaJson.created, viaJson.tags, 'note' in viaJson);
```

```
shallow shares items: true
deep: pen true true true
JSON: string {} false
```

| Cách | Lớp trong | `Date`, `Set`, `Map` | Vòng tham chiếu | Hàm |
|---|---|---|---|---|
| `{ ...x }` | dùng chung | dùng chung | giữ nguyên | giữ nguyên |
| `structuredClone(x)` | chép | chép đúng | được | báo lỗi |
| JSON | chép | hỏng | báo lỗi | mất |

Cách JSON biến `Date` thành chuỗi, `Set` thành `{}`, và bỏ `undefined`, tất cả trong im lặng.

### Khi nào object được dọn?

`samples/reachable.mjs` tạo một danh sách một triệu object với hai tên:

```javascript
// Run with --expose-gc. Real programs never call gc() themselves.
const megabytes = () => {
  gc();
  return Math.round(process.memoryUsage().heapUsed / 1024 / 1024 / 10) * 10;
};
const bigList = () => Array.from({ length: 1_000_000 }, (_, i) => ({ i }));

const start = megabytes();
let first = bigList();
let second = first;
console.log('kept by two names :', megabytes() - start > 20);
first = null;
console.log('kept by one name  :', megabytes() - start > 20);
second = null;
console.log('nobody can reach it:', megabytes() - start > 20);
```

`reachable.sh` chạy nó với cờ `--expose-gc`. Mỗi dòng trả lời "bộ nhớ còn bị giữ không?":

```
kept by two names : true
kept by one name  : true
nobody can reach it: false
```

Bỏ một tên thì chưa đủ. Phải không còn đường nào tới nó.

### Đo rò rỉ

`samples/leak.mjs` xử lý 200 000 yêu cầu và nhớ chúng theo ba cách:

```javascript
const heap = () => { gc(); return process.memoryUsage().heapUsed / 1024 / 1024; };

function growth(handle) {
  const start = heap();
  for (let i = 0; i < 200_000; i++) handle({ id: i, body: 'x'.repeat(20) + i });
  return heap() - start;
}

const all = new Map();
const recent = new Map();
const byObject = new WeakMap();

console.log('Map that never forgets grows:', growth((request) => all.set(request.id, request)) > 10);
console.log('Map with a limit grows      :', growth((request) => {
  recent.set(request.id, request);
  if (recent.size > 100) recent.delete(recent.keys().next().value);
}) > 10);
console.log('WeakMap grows               :', growth((request) => byObject.set(request, 'seen')) > 10);
console.log(all.size, recent.size);
```

```
Map that never forgets grows: true
Map with a limit grows      : false
WeakMap grows               : false
200000 100
```

- `all` giữ mọi yêu cầu mãi mãi.
- `recent` giữ tối đa 100. `Map` nhớ thứ tự thêm, nên khóa đầu tiên là khóa cũ nhất.
- `WeakMap` không giữ khóa: object khóa hết người dùng thì mục đó biến mất. Khóa phải là object (hoặc symbol chưa đăng ký), và không duyệt được danh sách.

## Cùng làm (We Do): bộ nhớ đệm có giới hạn

Giữ các mục **mới dùng gần đây**. Điền chỗ trống:

```javascript
get(key) {
  if (!this.#items.has(key)) return undefined;
  const value = this.#items.get(key);
  this.#items.____(key);
  this.#items.____(key, value);
  return value;
}

set(key, value) {
  this.#items.delete(key);
  this.#items.set(key, value);
  if (this.#items.size > this.#limit) this.#items.delete(this.#items.keys().____.value);
}
```

Gợi ý: `Map` duyệt theo thứ tự thêm. Làm sao đưa một khóa vừa dùng xuống cuối hàng?

Đáp án (`weDo.mjs`):

```javascript
export class RecentCache {
  #limit;
  #items = new Map();

  constructor(limit) {
    this.#limit = limit;
  }

  get(key) {
    if (!this.#items.has(key)) return undefined;
    const value = this.#items.get(key);
    this.#items.delete(key);
    this.#items.set(key, value);
    return value;
  }

  set(key, value) {
    this.#items.delete(key);
    this.#items.set(key, value);
    if (this.#items.size > this.#limit) this.#items.delete(this.#items.keys().next().value);
  }

  get size() {
    return this.#items.size;
  }
}

const cache = new RecentCache(2);
cache.set('a', 1);
cache.set('b', 2);
cache.get('a');
cache.set('c', 3);
console.log(cache.get('a'), cache.get('b'), cache.get('c'), cache.size);
```

```
1 undefined 3 2
```

`a` vừa được đọc nên còn lại, `b` bị loại.

## Tự làm (You Do)

1. `deepEqual(a, b)`: so nội dung của object và mảng thường. Để ý `NaN`, `null`, và `{ a: undefined }` với `{ b: 1 }`.
2. `deepFreeze(value)`: đóng băng cả bên trong. Object có vòng tham chiếu thì sao?
3. `createStore()` có `subscribe(listener)`, trả về hàm để hủy đăng ký.

Lời giải (`youDo.mjs`, kiểm tra bằng `memory.test.mjs`):

```javascript
/** Exercise 1: compare by content, for plain objects and arrays. */
export function deepEqual(a, b) {
  if (Object.is(a, b)) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null) return false;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  const keys = Object.keys(a);
  return keys.length === Object.keys(b).length
    && keys.every((key) => Object.hasOwn(b, key) && deepEqual(a[key], b[key]));
}

/** Exercise 2: freeze an object and everything inside it. */
export function deepFreeze(value) {
  if (typeof value !== 'object' || value === null || Object.isFrozen(value)) return value;
  Object.freeze(value);
  Object.values(value).forEach(deepFreeze);
  return value;
}

/** Exercise 3: subscribe, and return the way to unsubscribe. */
export function createStore() {
  const listeners = new Set();
  return {
    subscribe(listener) {
      listeners.add(listener);
      return () => listeners.delete(listener);
    },
    get listenerCount() {
      return listeners.size;
    },
  };
}
```

Ở bài 3, trả về hàm hủy khiến người dùng khó quên: họ cầm sẵn cách dọn dẹp ngay lúc đăng ký.

# Lỗi hay gặp

## 1. `fill([])` cho cùng một mảng

```javascript
const grid = new Array(3).fill([]);
grid[0].push('x');
console.log(grid);

const separate = Array.from({ length: 3 }, () => []);
separate[0].push('x');
console.log(separate);
```

```
[ [ 'x' ], [ 'x' ], [ 'x' ] ]
[ [ 'x' ], [], [] ]
```

Vì sao: `fill` nhận **một** giá trị và đặt cùng địa chỉ vào mọi ô.

Sửa: `Array.from({ length: 3 }, () => [])` gọi hàm cho từng ô.

## 2. Tưởng `const` hay `Object.freeze` khóa được tất cả

```javascript
const settings = { theme: 'light' };
settings.theme = 'dark';
console.log(settings.theme);

const frozen = Object.freeze({ theme: 'light', font: { size: 14 } });
try {
  frozen.theme = 'dark';
} catch (error) {
  console.log(error.name);
}
frozen.font.size = 99;
console.log(frozen);
```

```
dark
TypeError
{ theme: 'light', font: { size: 99 } }
```

Vì sao: `const` chỉ cấm gán lại biến. `freeze` chỉ khóa lớp ngoài. Trong file không phải module và không có `'use strict'`, gán vào object đóng băng còn bị bỏ qua mà không báo.

Sửa: dùng `deepFreeze`, hoặc cập nhật bất biến như bài 044.

## 3. Sao chép sâu object có hàm

```javascript
try {
  structuredClone({ name: 'pen', print() {} });
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
```

```
DataCloneError: print() {} could not be cloned.
```

Vì sao: hàm mang theo closure, không chép được.

Sửa: tách dữ liệu ra khỏi hành vi, rồi chỉ chép dữ liệu.

## 4. Đăng ký listener mỗi lần vẽ lại

Mỗi lần thêm một listener mới, listener cũ vẫn ở đó và giữ mọi thứ closure của nó thấy. Triệu chứng: bấm một lần mà chạy nhiều lần, và bộ nhớ tăng dần.

Sửa: gỡ khi không cần nữa, bằng hàm hủy hoặc `{ signal }`.

# Tóm tắt

- Biến giữ địa chỉ của object; gán là chép địa chỉ.
- Hàm sửa được object của người gọi, nhưng không đổi được biến của họ.
- `structuredClone` chép sâu dữ liệu; JSON làm hỏng vài loại giá trị.
- Object được dọn khi không còn đường nào tới nó.
- Bộ nhớ đệm cần giới hạn, listener cần gỡ.

Bài tiếp theo: `046-proxy-symbols`, xen vào giữa mỗi lần đọc và ghi object.
