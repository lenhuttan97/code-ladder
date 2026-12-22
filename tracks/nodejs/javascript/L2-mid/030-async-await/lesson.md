---
title: "async/await: viết code chờ như code thường"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/029-promises
status: verified
scene3d: null
sources:
  - https://javascript.info/async-await
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lại chuỗi `.then` bằng `async` và `await`, bắt lỗi bằng `try/catch`.
2. Giải thích `await` dừng cái gì và không dừng cái gì.
3. Chạy các việc độc lập cùng lúc thay vì lần lượt.
4. Tránh bốn lỗi `await` hay gặp trong `if`, `forEach`, `filter` và `return`.

# Giải thích

Chuỗi `.then` ở bài 029 đã phẳng, nhưng vẫn khác code thường: muốn dùng `user` ở bước ba phải truyền nó qua bước hai, và `if` hay vòng lặp thì khó viết. `async/await` là cú pháp viết trên nền Promise để giải quyết việc đó.

- `async` trước hàm: hàm **luôn trả về Promise**. `return x` thành Promise có giá trị `x`; `throw` thành Promise thất bại.
- `await promise`: tạm dừng **hàm này** tới khi có kết quả, rồi lấy giá trị ra. Promise thất bại thì `await` **ném lỗi**, nên `try/catch` bắt được.

## `await` không dừng chương trình

Nó chỉ dừng hàm chứa nó. Nơi gọi vẫn chạy tiếp ngay, và mọi việc khác cũng vậy. `await` chỉ dùng được trong hàm `async`, hoặc ở ngoài cùng của module.

# Ví dụ

## Ví dụ mẫu (I Do)

### Đọc từ trên xuống

```javascript
const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));

const getUser = (id) => (id > 0 ? later({ id, name: 'Lan' }) : Promise.reject(new Error(`no user ${id}`)));
const getOrders = (user) => later([{ id: 'DH-1', owner: user.name }]);

async function describeOrders(id) {
  try {
    const user = await getUser(id);
    const orders = await getOrders(user);
    return `${user.name} có ${orders.length} đơn`;
  } catch (error) {
    return `không tải được: ${error.message}`;
  }
}

console.log(await describeOrders(1));
console.log(await describeOrders(-1));
console.log('without await:', describeOrders(1));
```

Kết quả của `demo.mjs`:

```
Lan có 1 đơn
không tải được: no user -1
without await: Promise { <pending> }
```

- `user` vẫn dùng được ở dòng `return`, không phải truyền qua từng bước.
- Một `try/catch` bắt lỗi của cả hai bước.
- Quên `await` thì nhận Promise, chưa phải kết quả.

### Ai chạy trước?

```javascript
async function work() {
  console.log('2. inside, before await');
  await null;
  console.log('4. inside, after await');
}

console.log('1. before');
const promise = work();
console.log('3. after the call');
await promise;
console.log('5. finished');
```

Kết quả của `order.mjs`:

```
1. before
2. inside, before await
3. after the call
4. inside, after await
5. finished
```

Hàm `async` chạy ngay như hàm thường cho tới `await` **đầu tiên**. Tới đó nó nhường, và nơi gọi đi tiếp.

### Lần lượt hay cùng lúc?

```javascript
const load = (name) => new Promise((resolve) => setTimeout(() => resolve(name), 100));

async function timed(label, run) {
  const start = performance.now();
  const result = await run();
  console.log(label, result, `about ${Math.round((performance.now() - start) / 100) / 10}s`);
}

await timed('one by one:', async () => [await load('a'), await load('b'), await load('c')]);
await timed('together:  ', () => Promise.all([load('a'), load('b'), load('c')]));
await timed('from a list:', () => Promise.all(['a', 'b', 'c'].map((name) => load(name))));
```

Kết quả của `parallel.mjs`:

```
one by one: [ 'a', 'b', 'c' ] about 0.3s
together:   [ 'a', 'b', 'c' ] about 0.1s
from a list: [ 'a', 'b', 'c' ] about 0.1s
```

`await` từng dòng nghĩa là việc sau chỉ bắt đầu khi việc trước xong. Nếu chúng không cần kết quả của nhau, hãy bắt đầu tất cả rồi chờ một lần bằng `Promise.all`.

## Cùng làm (We Do): giá sau giảm

Giá và mức giảm đến từ hai nơi độc lập:

```js
____ function finalPrice(product) {
  const [price, discount] = await ____([getPrice(product), getDiscount()]);
  if (price === undefined) {
    ____ new Error(`unknown product ${product}`);
  }
  return ____;
}
```

Gợi ý: `getDiscount` có cần biết giá không? Trong hàm `async`, làm gì để Promise trả về thành thất bại?

Đáp án (`we_do.mjs`):

```javascript
const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));
const getPrice = (product) => later({ trà: 30000, bánh: 45000 }[product]);
const getDiscount = () => later(0.1);

async function finalPrice(product) {
  const [price, discount] = await Promise.all([getPrice(product), getDiscount()]);
  if (price === undefined) {
    throw new Error(`unknown product ${product}`);
  }
  return price * (1 - discount);
}

console.log(await finalPrice('trà'));
await finalPrice('xe').catch((error) => console.log(error.message));
```

```
27000
unknown product xe
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `retry(task, { times, delay })`: thử lại khi lỗi, chờ lâu gấp đôi mỗi lần, và ném lỗi cuối cùng nếu hết lượt.
2. `mapInOrder(items, fn)`: chạy **từng cái một**, đúng thứ tự.
3. `mapWithLimit(items, limit, fn)`: chạy tối đa `limit` việc cùng lúc, kết quả giữ thứ tự ban đầu. Gợi ý: cho `limit` "công nhân" cùng lấy việc từ một danh sách.

```javascript
// module: solutions for the exercises
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

export async function retry(task, { times = 3, delay = 10 } = {}) {
  for (let attempt = 1; ; attempt += 1) {
    try {
      return await task();
    } catch (error) {
      if (attempt >= times) {
        throw error;
      }
      await wait(delay * 2 ** (attempt - 1));
    }
  }
}

export async function mapInOrder(items, fn) {
  const results = [];
  for (const item of items) {
    results.push(await fn(item));
  }
  return results;
}

export async function mapWithLimit(items, limit, fn) {
  const results = new Array(items.length);
  let next = 0;
  async function worker() {
    while (next < items.length) {
      const index = next;
      next += 1;
      results[index] = await fn(items[index]);
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, worker));
  return results;
}
```

Bài 3: các công nhân dùng chung biến `next`. Không sợ hai công nhân lấy trùng việc, vì giữa `const index = next` và `next += 1` không có `await`, nên không ai chen vào được.

# Lỗi hay gặp

```javascript
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const isAdmin = async () => false;

if (isAdmin()) {
  console.log('forgot await: everyone is an admin');
}

const saved = [];
[1, 2].forEach(async (id) => {
  await wait(1);
  saved.push(id);
});
console.log('forEach does not wait:', saved);

async function returnsWithoutAwait() {
  try {
    return Promise.reject(new Error('down'));
  } catch {
    return 'handled';
  }
}
async function returnsWithAwait() {
  try {
    return await Promise.reject(new Error('down'));
  } catch {
    return 'handled';
  }
}
console.log('return promise:', await returnsWithoutAwait().catch(() => 'escaped the catch'));
console.log('return await:  ', await returnsWithAwait());

const evens = [1, 2, 3].filter(async (n) => n % 2 === 0);
console.log('async filter keeps everything:', evens);
```

Kết quả của `misconceptions.mjs`:

```
forgot await: everyone is an admin
forEach does not wait: []
return promise: escaped the catch
return await:   handled
async filter keeps everything: [ 1, 2, 3 ]
```

1. **Quên `await` trong `if`.** Promise là một object, và object luôn truthy. Lỗi này từng gây ra lỗ hổng phân quyền thật.
2. **`forEach` với hàm `async`.** `forEach` không chờ ai. Dùng `for...of` để chạy lần lượt, hoặc `Promise.all(items.map(...))` để chạy cùng lúc.
3. **`return promise` trong `try`.** Lỗi xảy ra sau khi hàm đã ra khỏi `try`, nên `catch` không thấy. Bên trong `try` phải viết `return await`.
4. **`filter` với hàm `async`.** Mỗi lần gọi trả về Promise, luôn truthy, nên giữ lại tất cả. Tính xong mọi điều kiện bằng `Promise.all` trước, rồi mới lọc.

# Tóm tắt

- Hàm `async` luôn trả về Promise; `await` lấy giá trị ra hoặc ném lỗi.
- `await` chỉ tạm dừng hàm chứa nó.
- Việc độc lập thì dùng `Promise.all`; việc phụ thuộc nhau thì `await` lần lượt.
- Không dùng hàm `async` với `forEach` và `filter`.

Bài tiếp theo: `031-event-loop-basics`, ai quyết định việc nào chạy trước.
