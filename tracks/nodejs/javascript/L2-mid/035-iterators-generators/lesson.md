---
title: "Iterator và generator: tự tạo thứ lặp được"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/034-map-set
status: verified
scene3d: null
sources:
  - https://javascript.info/generators
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Iteration_protocols
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích `for...of` hỏi một đối tượng điều gì để lặp qua nó.
2. Làm cho class của mình lặp được bằng `Symbol.iterator`.
3. Viết cùng thứ đó ngắn hơn bằng generator `function*` và `yield`.
4. Dùng generator cho dãy vô hạn và dữ liệu tải từng phần.

# Giải thích

Bài 034 dùng `for...of` trên `Map` và `Set`. Nó cũng chạy trên mảng và chuỗi, nhưng không chạy trên object thường. Điều gì làm nên khác biệt?

Đó là một thỏa thuận gồm hai phần:

- **Iterable** (lặp được): có phương thức tên `Symbol.iterator`, trả về một iterator.
- **Iterator**: có phương thức `next()`, trả về `{ value, done }`.

`for...of`, `[...x]`, destructuring và `Promise.all` đều chỉ dựa vào thỏa thuận này. Đối tượng nào tuân theo thì dùng được với tất cả.

`Symbol.iterator` là một khóa đặc biệt, bảo đảm không trùng với bất kỳ tên thuộc tính nào bạn đặt.

## Generator

`function*` tạo ra iterator mà không phải tự viết `next()`. Gọi nó **chưa chạy** thân hàm. Mỗi lần `next()`, thân hàm chạy tới `yield` kế tiếp, đưa giá trị ra rồi **đứng yên** ở đó, giữ nguyên mọi biến.

# Ví dụ

## Ví dụ mẫu (I Do)

### Làm bằng tay điều `for...of` làm

```javascript
const letters = ['a', 'b'];
const iterator = letters[Symbol.iterator]();

console.log(iterator.next());
console.log(iterator.next());
console.log(iterator.next());
```

Kết quả của `protocol.mjs`:

```
{ value: 'a', done: false }
{ value: 'b', done: false }
{ value: undefined, done: true }
```

### Class lặp được

```javascript
class Range {
  constructor(from, to) {
    this.from = from;
    this.to = to;
  }

  [Symbol.iterator]() {
    let current = this.from;
    const { to } = this;
    return {
      next() {
        if (current > to) {
          return { value: undefined, done: true };
        }
        const value = current;
        current += 1;
        return { value, done: false };
      },
    };
  }
}

const range = new Range(1, 4);
for (const n of range) {
  console.log(n);
}
console.log([...range], Math.max(...range));
const [first, second] = range;
console.log(first, second);
```

Kết quả của `range.mjs`:

```
1
2
3
4
[ 1, 2, 3, 4 ] 4
1 2
```

- Tên phương thức viết trong ngoặc vuông vì nó là một giá trị (`Symbol`), không phải chữ.
- `current` nằm trong closure (bài 021) và được tạo mới mỗi lần lặp, nên lặp nhiều lần được.
- Chỉ viết một phương thức mà có luôn `for...of`, spread, `Math.max(...)` và destructuring.

### Cùng việc đó bằng generator

```javascript
class Range {
  constructor(from, to) {
    this.from = from;
    this.to = to;
  }

  *[Symbol.iterator]() {
    for (let n = this.from; n <= this.to; n += 1) {
      yield n;
    }
  }
}
console.log([...new Range(1, 4)]);

function* steps() {
  console.log('  start');
  yield 'one';
  console.log('  between');
  yield 'two';
  console.log('  end');
}

const run = steps();
console.log('created');
console.log(run.next());
console.log(run.next());
console.log(run.next());
```

Kết quả của `generator.mjs`:

```
[ 1, 2, 3, 4 ]
created
  start
{ value: 'one', done: false }
  between
{ value: 'two', done: false }
  end
{ value: undefined, done: true }
```

Mười dòng trong `Range` còn ba. Phần sau cho thấy thân hàm chạy từng đoạn: `start` chỉ in khi có `next()` đầu tiên, sau `created`.

### Dãy vô hạn

```javascript
function* naturals() {
  for (let n = 1; ; n += 1) {
    yield n;
  }
}

const result = naturals()
  .filter((n) => n % 7 === 0)
  .map((n) => n * n)
  .take(3);

console.log([...result]);
```

Kết quả của `infinite.mjs`:

```
[ 49, 196, 441 ]
```

`for (;;)` không treo máy, vì mỗi số chỉ được tạo ra khi có người hỏi. `filter`, `map`, `take` trên iterator có từ Node.js 22; chúng làm việc với từng phần tử và dừng sau khi đủ 3 số.

## Cùng làm (We Do): chia lô

```js
function* batches(items, size) {
  let batch = [];
  for (const item of items) {
    batch.push(item);
    if (____) {
      ____ batch;
      batch = ____;
    }
  }
  if (____) {
    yield batch;
  }
}
```

Gợi ý: 5 phần tử với lô 2 thì phần tử cuối được trả ra ở đâu? Danh sách rỗng thì trả ra mấy lô?

Đáp án (`we_do.mjs`):

```javascript
function* batches(items, size) {
  let batch = [];
  for (const item of items) {
    batch.push(item);
    if (batch.length === size) {
      yield batch;
      batch = [];
    }
  }
  if (batch.length > 0) {
    yield batch;
  }
}

console.log([...batches([1, 2, 3, 4, 5], 2)]);
```

```
[ [ 1, 2 ], [ 3, 4 ], [ 5 ] ]
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `zip(first, second)`: ghép từng cặp, dừng ở bên ngắn hơn.
2. `walk(node)`: đi qua cây thư mục, trả ra tên từng mục. Gợi ý: `yield*` trả ra mọi phần tử của một iterable khác.
3. `pages(loadPage)`: API trả về từng trang; người dùng chỉ muốn lặp qua từng phần tử. Dùng `async function*` và `for await`.

```javascript
// module: solutions for the exercises
export function* zip(first, second) {
  const other = second[Symbol.iterator]();
  for (const value of first) {
    const { value: partner, done } = other.next();
    if (done) {
      return;
    }
    yield [value, partner];
  }
}

export function* walk(node) {
  yield node.name;
  for (const child of node.children ?? []) {
    yield* walk(child);
  }
}

export async function* pages(loadPage) {
  let cursor = 1;
  while (cursor !== null) {
    const { items, next } = await loadPage(cursor);
    yield* items;
    cursor = next;
  }
}
```

Ở bài 3, nơi gọi dừng lại sau 3 phần tử thì trang thứ ba không bao giờ được tải. Test kiểm tra đúng điều đó.

# Lỗi hay gặp

```javascript
function* two() {
  yield 1;
  yield 2;
}

const once = two();
console.log('first pass:', [...once], '| second pass:', [...once]);

const settings = { theme: 'dark' };
try {
  for (const value of settings) {
    console.log(value);
  }
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
console.log('entries work:', Object.entries(settings));

function* withReturn() {
  yield 1;
  return 2;
}
console.log('return value is not listed:', [...withReturn()]);

console.log('an array has map and length, a generator has length:', two().length);
```

Kết quả của `misconceptions.mjs`:

```
first pass: [ 1, 2 ] | second pass: []
TypeError: settings is not iterable
entries work: [ [ 'theme', 'dark' ] ]
return value is not listed: [ 1 ]
an array has map and length, a generator has length: undefined
```

1. **Dùng một generator hai lần.** Lần sau đã cạn. Gọi lại hàm để có cái mới, hoặc đổi sang mảng.
2. **`for...of` trên object thường.** Object không có `Symbol.iterator`. Dùng `Object.entries(obj)`.
3. **Dùng `return` để đưa ra phần tử cuối.** Giá trị `return` bị bỏ qua khi lặp. Dùng `yield`.
4. **Tìm `length` hay chỉ số trên generator.** Nó không biết trước có bao nhiêu phần tử.

# Tóm tắt

- Iterable có `Symbol.iterator`; iterator có `next()` trả về `{ value, done }`.
- `function*` và `yield` viết iterator như viết vòng lặp.
- Giá trị được tạo khi cần, nên dãy vô hạn và dữ liệu lớn đều ổn.
- `yield*` nối một iterable khác; `for await` cho nguồn bất đồng bộ.

Bài tiếp theo: `036-regex`, tìm và trích dữ liệu trong chuỗi theo mẫu.
