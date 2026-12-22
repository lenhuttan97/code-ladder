---
title: "Promise: lời hứa về một kết quả"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/028-callbacks
status: verified
scene3d: null
sources:
  - https://javascript.info/promise-basics
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nêu ba trạng thái của Promise và quy tắc chuyển trạng thái.
2. Nối nhiều bước bằng `.then`, và bắt lỗi của cả chuỗi bằng một `.catch`.
3. Bọc một hàm dùng callback thành hàm trả về Promise.
4. Chọn đúng giữa `Promise.all`, `allSettled`, `any` và `race`.

# Giải thích

Bài 028 đưa callback **vào** hàm. Promise đảo lại: hàm trả **ra** một object đại diện cho kết quả sẽ có. Có object trong tay, bạn cất nó vào biến, truyền đi, gom nhiều cái lại.

Quay lại quán có thẻ rung: Promise chính là cái thẻ. Bạn cầm nó ngay lập tức, còn món thì đến sau.

## Ba trạng thái

```text
            ┌──> fulfilled (có giá trị)
pending ────┤
            └──> rejected  (có lỗi)
```

Promise chỉ đổi trạng thái **một lần**, rồi giữ nguyên mãi mãi. Vì vậy nó không mắc lỗi "gọi callback hai lần".

## `.then` tạo ra Promise mới

Đây là phần quan trọng nhất. `.then(fn)` trả về một Promise **mới**, và kết quả của nó phụ thuộc vào `fn`:

| `fn` làm gì | Promise mới |
|---|---|
| `return giá_trị` | thành công với giá trị đó |
| `return promise_khác` | **chờ** promise đó rồi lấy kết quả của nó |
| `throw lỗi` | thất bại với lỗi đó |

Khi một bước thất bại, mọi `.then` phía sau bị bỏ qua cho tới `.catch` gần nhất.

# Ví dụ

## Ví dụ mẫu (I Do)

### Tạo và nối

```javascript
function fetchUser(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id <= 0) {
        reject(new Error(`no user ${id}`));
      } else {
        resolve({ id, name: 'Lan' });
      }
    }, 5);
  });
}

const promise = fetchUser(7);
console.log('right now:', promise);

fetchUser(7)
  .then((user) => user.name.toUpperCase())
  .then((name) => {
    console.log('then:', name);
    return fetchUser(-1);
  })
  .then(() => console.log('skipped'))
  .catch((error) => console.log('catch:', error.message))
  .finally(() => console.log('finally'));
```

Kết quả của `demo.mjs`:

```
right now: Promise { <pending> }
then: LAN
catch: no user -1
finally
```

- `new Promise((resolve, reject) => ...)`: gọi `resolve` khi có kết quả, `reject` khi có lỗi.
- In ngay thì thấy `<pending>`: có thẻ, chưa có món.
- `fetchUser(-1)` thất bại, nên `skipped` không được in, và `.catch` nhận lỗi.

### Kim tự tháp biến mất

Ba bước của `pyramid.mjs` ở bài 028, viết lại:

```javascript
const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));

const getUser = (id) => later({ id, name: 'Lan' });
const getOrders = (user) => later([{ id: 'DH-1', owner: user.name }]);
const getItems = (order) => later([`trà của ${order.owner}`]);

getUser(1)
  .then((user) => getOrders(user))
  .then((orders) => getItems(orders[0]))
  .then((items) => console.log(items))
  .catch((error) => console.log('any step failed:', error));
```

Kết quả của `flat_chain.mjs`:

```
[ 'trà của Lan' ]
```

Các bước nằm thẳng hàng theo đúng thứ tự, và một `.catch` lo lỗi của **mọi** bước.

### Gom nhiều Promise

```javascript
const succeed = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

console.log('all:       ', await Promise.all([succeed('slow', 20), succeed('fast', 1)]));

await Promise.all([succeed('a', 20), fail('b is down', 1)]).catch((error) => console.log('all fails: ', error.message));

const settled = await Promise.allSettled([succeed('a', 1), fail('b is down', 1)]);
console.log('allSettled:', settled.map((result) => result.value ?? result.reason.message));

console.log('any:       ', await Promise.any([fail('mirror 1', 1), succeed('mirror 2', 5)]));
console.log('race:      ', await Promise.race([succeed('slow', 20), succeed('fast', 1)]));
```

Kết quả của `combine.mjs`:

```
all:        [ 'slow', 'fast' ]
all fails:  b is down
allSettled: [ 'a', 'b is down' ]
any:        mirror 2
race:       fast
```

| Hàm | Dùng khi |
|---|---|
| `all` | cần **tất cả**; một cái lỗi là lỗi luôn |
| `allSettled` | muốn biết kết quả của từng cái, kể cả lỗi |
| `any` | cần **một** cái thành công, như thử nhiều máy chủ |
| `race` | lấy cái xong trước, dù thành công hay lỗi |

File `.mjs` cho phép dùng `await` để chờ Promise ngay ở ngoài cùng; bài 030 giải thích kỹ.

## Cùng làm (We Do): đổi callback thành Promise

```js
function divideLater(a, b) {
  return new Promise((____, ____) => {
    setTimeout(() => {
      if (b === 0) {
        ____(new Error('cannot divide by zero'));
        return;
      }
      ____(a / b);
    }, 5);
  });
}

divideLater(100, 5)
  .then((result) => ____ divideLater(result, 2))
  .then((result) => console.log(result));
```

Gợi ý: hàm mũi tên có ngoặc nhọn và không có ngoặc nhọn khác nhau ở chỗ nào? Dòng `.then` này có cần chữ `return` không?

Đáp án (`we_do.mjs`): `resolve, reject`; `reject`; `resolve`. Chỗ trống cuối để **trống**, vì hàm mũi tên không có `{ }` tự trả về.

```javascript
function divideLater(a, b) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (b === 0) {
        reject(new Error('cannot divide by zero'));
        return;
      }
      resolve(a / b);
    }, 5);
  });
}

divideLater(100, 5)
  .then((result) => divideLater(result, 2))
  .then((result) => console.log(result));

divideLater(1, 0).catch((error) => console.log(error.message));
```

```
cannot divide by zero
10
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `delay(ms, value)`: Promise thành công với `value` sau `ms` mili giây.
2. `withTimeout(promise, ms)`: thất bại nếu `promise` chưa xong sau `ms`. Gợi ý: `race`. Nhớ hủy timer khi không cần nữa.
3. `promisify(fn)`: biến hàm dùng callback `(error, result)` thành hàm trả về Promise.

```javascript
// module: solutions for the exercises
export const delay = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms));

export function withTimeout(promise, ms) {
  let timer;
  const timeout = new Promise((resolve, reject) => {
    timer = setTimeout(() => reject(new Error(`timed out after ${ms} ms`)), ms);
  });
  return Promise.race([promise, timeout]).finally(() => clearTimeout(timer));
}

export function promisify(fn) {
  return (...args) =>
    new Promise((resolve, reject) => {
      fn(...args, (error, result) => (error ? reject(error) : resolve(result)));
    });
}
```

Node.js có sẵn `promisify` trong `node:util`, và phần lớn module có bản dùng Promise, như `node:fs/promises`.

# Lỗi hay gặp

```javascript
const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));

await later('user')
  .then((user) => {
    later(`${user} orders`);
  })
  .then((orders) => console.log('forgot return:', orders));

await Promise.reject(new Error('down'))
  .catch((error) => console.log('logged:', error.message))
  .then(() => console.log('the chain continues as if nothing failed'));

let runs = 0;
const promise = new Promise((resolve) => {
  runs += 1;
  resolve('done');
});
await promise;
await promise;
console.log('executor runs:', runs);

const single = new Promise((resolve, reject) => {
  resolve('first');
  resolve('second');
  reject(new Error('third'));
});
console.log('settles once:', await single);

process.once('unhandledRejection', (error) => console.log('nobody caught:', error.message));
Promise.reject(new Error('lost'));
await later();
```

Kết quả của `misconceptions.mjs`:

```
forgot return: undefined
logged: down
the chain continues as if nothing failed
executor runs: 1
settles once: first
nobody caught: lost
```

1. **Quên `return` trong `.then` có `{ }`.** Bước sau nhận `undefined` và không chờ. Đây là lỗi hay gặp nhất với Promise.
2. **`.catch` giữa chuỗi rồi đi tiếp.** Sau `.catch`, chuỗi coi như đã ổn. Muốn dừng thì `throw` lại trong `.catch`.
3. **Tưởng Promise chạy khi `.then`.** Hàm truyền vào `new Promise` chạy **ngay** và một lần. Muốn chạy lại, như khi thử lại, thì phải gọi lại hàm tạo ra Promise.
4. **Không ai bắt lỗi.** Mặc định Node.js in lỗi và **dừng** chương trình khi có `unhandledRejection`. Mỗi chuỗi phải kết thúc bằng `.catch`, hoặc được trả về cho nơi gọi.

# Tóm tắt

- Promise có ba trạng thái và chỉ đổi một lần.
- `.then` trả về Promise mới; nhớ `return` để bước sau chờ được.
- Một `.catch` cuối chuỗi bắt lỗi của mọi bước trước.
- `all` cần tất cả, `allSettled` xem từng cái, `any` cần một, `race` lấy cái nhanh nhất.

Bài tiếp theo: `030-async-await`, viết chuỗi Promise như code bình thường.
