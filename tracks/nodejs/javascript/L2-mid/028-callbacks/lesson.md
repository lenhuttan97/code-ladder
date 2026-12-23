---
title: "Callback: \"xong thì gọi tôi\""
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/027-error-handling
status: verified
scene3d: null
sources:
  - https://javascript.info/callbacks
  - https://developer.mozilla.org/en-US/docs/Glossary/Callback_function
  - https://nodejs.org/docs/latest-v22.x/api/errors.html#error-first-callbacks
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao kết quả của việc bất đồng bộ không thể `return` như bình thường.
2. Viết và gọi hàm theo quy ước callback nhận lỗi trước: `(error, result)`.
3. Dự đoán thứ tự in của code có `setTimeout`.
4. Nhận ra "callback hell" và nêu ba vấn đề của nó.

# Giải thích

Bài 013 truyền hàm cho `map` và `filter`. Hàm truyền vào để người khác gọi là **callback**. `map` gọi nó ngay lập tức. Bài này nói về callback được gọi **sau**.

## Vì sao phải "sau"?

JavaScript chạy code của bạn trên **một** luồng. Đọc file hay gọi mạng mất từ vài mili giây tới vài giây. Đứng chờ thì mọi thứ khác đứng theo. Nên những việc đó chạy kiểu: bắt đầu việc, **đi tiếp ngay**, và khi có kết quả thì gọi callback.

Giống như gọi món ở quán có thẻ rung: bạn nhận thẻ rồi về bàn. Món xong thì thẻ rung. Bạn không đứng ở quầy chờ, và người thu ngân không thể đưa món cho bạn ngay lúc đặt.

Hệ quả: hàm bất đồng bộ **không thể `return` kết quả**, vì lúc `return` thì kết quả chưa có.

## Quy ước lỗi trước

Lỗi cũng đến sau, nên `throw` không tới được nơi gọi. Node.js dùng quy ước: callback nhận `(error, result)`.

- Thành công: `callback(null, result)`.
- Thất bại: `callback(new Error(...))`.
- Nơi nhận luôn kiểm tra `error` trước.
- Gọi callback **đúng một lần**.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự chạy

`setTimeout(fn, ms)` gọi `fn` sau ít nhất `ms` mili giây. Ở đây nó đóng vai một lời gọi mạng:

```javascript
function fetchUser(id, callback) {
  setTimeout(() => {
    if (id <= 0) {
      callback(new Error(`no user ${id}`));
      return;
    }
    callback(null, { id, name: 'Lan' });
  }, 10);
}

console.log('1. ask');
fetchUser(7, (error, user) => {
  console.log('3. answer:', user.name);
  fetchUser(-1, (secondError) => {
    console.log('4. failed:', secondError.message);
  });
});
console.log('2. keep working');
```

Kết quả của `demo.mjs`:

```
1. ask
2. keep working
3. answer: Lan
4. failed: no user -1
```

- Dòng `2` in trước dòng `3`: `fetchUser` trở về ngay, callback chạy sau.
- Có `return` sau khi báo lỗi, để callback không bị gọi lần nữa.
- Lời gọi thứ hai cần kết quả của lời gọi thứ nhất, nên phải nằm **bên trong** callback.

### Callback hell

Ba bước phụ thuộc nhau, có kiểm tra lỗi đầy đủ:

```javascript
const later = (value, callback) => setTimeout(() => callback(null, value), 5);

const getUser = (id, callback) => later({ id, name: 'Lan' }, callback);
const getOrders = (user, callback) => later([{ id: 'DH-1', owner: user.name }], callback);
const getItems = (order, callback) => later([`trà của ${order.owner}`], callback);

getUser(1, (userError, user) => {
  if (userError) {
    console.log(userError);
  } else {
    getOrders(user, (ordersError, orders) => {
      if (ordersError) {
        console.log(ordersError);
      } else {
        getItems(orders[0], (itemsError, items) => {
          if (itemsError) {
            console.log(itemsError);
          } else {
            console.log(items);
          }
        });
      }
    });
  }
});
```

Kết quả của `pyramid.mjs`:

```
[ 'trà của Lan' ]
```

Ba vấn đề:

1. Code trôi dần sang phải, và thứ tự các bước khó thấy.
2. Kiểm tra lỗi phải lặp lại ở mỗi tầng; quên một chỗ là lỗi biến mất.
3. Khó làm những việc như "chạy ba việc cùng lúc rồi gom kết quả".

Bài 029 và 030 giải quyết cả ba. Bạn vẫn cần hiểu callback, vì timer, sự kiện và nhiều API cũ của Node.js dùng nó.

## Cùng làm (We Do): chia sau

```js
function divideLater(a, b, callback) {
  setTimeout(() => {
    if (b === 0) {
      callback(____);
      ____;
    }
    callback(____, ____);
  }, 5);
}
```

Gợi ý: thiếu chỗ trống thứ hai thì khi chia cho 0, callback chạy mấy lần?

Đáp án (`we_do.mjs`):

```javascript
function divideLater(a, b, callback) {
  setTimeout(() => {
    if (b === 0) {
      callback(new Error('cannot divide by zero'));
      return;
    }
    callback(null, a / b);
  }, 5);
}

divideLater(10, 2, (error, result) => console.log(error, result));
divideLater(1, 0, (error, result) => console.log(error.message, result));
```

```
null 5
cannot divide by zero undefined
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `repeat(times, delay, onTick, onDone)`: gọi `onTick(1)`, `onTick(2)`, ... rồi `onDone()`. Dùng `setInterval` và `clearInterval`.
2. `runAll(tasks, callback)`: chạy mọi tác vụ **cùng lúc**, trả kết quả theo thứ tự ban đầu; một cái lỗi thì báo lỗi đúng một lần. Bài này khó hơn vẻ ngoài.

```javascript
// module: solutions for the exercises
export function repeat(times, delay, onTick, onDone) {
  let count = 0;
  const timer = setInterval(() => {
    count += 1;
    onTick(count);
    if (count === times) {
      clearInterval(timer);
      onDone();
    }
  }, delay);
}

export function runAll(tasks, callback) {
  const results = [];
  let remaining = tasks.length;
  let failed = false;
  if (remaining === 0) {
    queueMicrotask(() => callback(null, results));
    return;
  }
  tasks.forEach((task, index) => {
    task((error, value) => {
      if (failed) {
        return;
      }
      if (error) {
        failed = true;
        callback(error);
        return;
      }
      results[index] = value;
      remaining -= 1;
      if (remaining === 0) {
        callback(null, results);
      }
    });
  });
}
```

Để ý `runAll` phải tự đếm, tự nhớ đã lỗi chưa, tự xử lý danh sách rỗng. `Promise.all` ở bài sau làm hết những việc này.

# Lỗi hay gặp

```javascript
const later = (value, callback) => setTimeout(() => callback(null, value), 5);

function getPrice() {
  let price;
  later(30000, (error, value) => {
    price = value;
  });
  return price;
}
console.log('returned too early:', getPrice());

function check(age, callback) {
  if (age < 18) {
    callback(new Error('too young'));
  }
  callback(null, 'welcome');
}
check(10, (error, message) => console.log('called:', error?.message, message));

function sayHi() {
  return 'hi';
}
try {
  setTimeout(sayHi(), 0);
} catch (error) {
  console.log(`${error.name}: ${error.message.split('\n')[0]}`);
}
```

Kết quả của `misconceptions.mjs`:

```
returned too early: undefined
called: too young undefined
called: undefined welcome
TypeError: The "callback" argument must be of type function. Received type string ('hi')
```

1. **`return` kết quả của việc bất đồng bộ.** `price` được gán **sau khi** hàm đã trở về, nên nhận `undefined`. Phải dùng kết quả bên trong callback.
2. **Quên `return` sau khi báo lỗi.** Callback chạy hai lần: một lần báo lỗi, một lần báo thành công.
3. **Gọi hàm thay vì đưa hàm.** `sayHi()` chạy ngay và đưa chuỗi `'hi'` cho `setTimeout`. Viết `setTimeout(sayHi, 0)`.

# Tóm tắt

- Callback bất đồng bộ được gọi sau khi code hiện tại chạy xong.
- Kết quả chỉ dùng được bên trong callback, không `return` ra được.
- Quy ước Node.js: `(error, result)`, gọi đúng một lần.
- Nhiều bước nối nhau bằng callback thì lồng sâu và dễ sót lỗi.

Bài tiếp theo: `029-promises`, một object đại diện cho kết quả sẽ có.
