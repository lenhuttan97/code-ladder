---
title: "Xử lý lỗi: ném đúng chỗ, bắt đúng loại"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/024-classes
status: verified
scene3d: null
sources:
  - https://javascript.info/error-handling
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dự đoán thứ tự chạy của `try`, `catch`, `finally`.
2. Ném lỗi bằng `throw new Error(...)` khi hàm không làm được việc của nó.
3. Tạo class lỗi riêng và chỉ bắt đúng loại lỗi mình xử lý được.
4. Bọc lỗi cấp thấp bằng thông điệp có ngữ cảnh mà không làm mất nguyên nhân.

# Giải thích

Bài 018 dùng `try/catch` khi `JSON.parse` gặp chuỗi sai. Bài 025 ném lỗi khi rút quá số dư. Giờ ta xem cơ chế đầy đủ.

Khi `throw` chạy, JavaScript **dừng** hàm hiện tại và đi ngược lên từng nơi gọi, tới khi gặp một `catch`. Không gặp cái nào thì chương trình dừng và in stack trace.

```text
try      chạy; có lỗi thì nhảy sang catch ngay, bỏ các dòng còn lại
catch    chỉ chạy khi có lỗi
finally  luôn chạy, dù ổn, có lỗi, hay có return
```

## Hai loại lỗi

- **Lỗi đã lường trước**: người dùng nhập sai, file không có, hết hàng. Chương trình biết phải làm gì tiếp.
- **Lỗi lập trình (bug)**: đọc thuộc tính của `undefined`, gõ sai tên hàm. Phải sửa code, không phải `catch`.

Bắt chung hai loại rồi báo "dữ liệu không hợp lệ" sẽ giấu bug rất lâu. Class lỗi riêng giúp phân biệt.

## Bắt ở đâu?

Bắt ở nơi **quyết định được bước tiếp theo**. Hàm đọc file không biết nên hỏi lại người dùng hay dùng giá trị mặc định; nơi gọi nó mới biết. Không biết làm gì thì để lỗi đi tiếp.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự chạy

```javascript
function readSettings(text) {
  try {
    const settings = JSON.parse(text);
    console.log('parsed');
    return settings;
  } catch (error) {
    console.log(`${error.name} caught, using defaults`);
    return { theme: 'light' };
  } finally {
    console.log('finished reading');
  }
}

console.log(readSettings('{"theme":"dark"}'));
console.log(readSettings('{theme}'));
```

Kết quả của `demo.mjs`:

```
parsed
finished reading
{ theme: 'dark' }
SyntaxError caught, using defaults
finished reading
{ theme: 'light' }
```

Lần sau, `parsed` không được in: lỗi ở dòng `JSON.parse` làm bỏ qua phần còn lại của `try`. `finished reading` in cả hai lần, dù `return` đã chạy trước đó.

### Class lỗi riêng

```javascript
class ValidationError extends Error {
  constructor(field, message) {
    super(message);
    this.name = 'ValidationError';
    this.field = field;
  }
}

function register({ email, age }) {
  if (!email?.includes('@')) {
    throw new ValidationError('email', 'email is not valid');
  }
  if (age < 18) {
    throw new ValidationError('age', 'must be at least 18');
  }
  return `welcome ${email}`;
}

for (const form of [{ email: 'lan@example.com', age: 20 }, { email: 'lan', age: 20 }, undefined]) {
  try {
    console.log(register(form));
  } catch (error) {
    if (!(error instanceof ValidationError)) {
      console.log('a bug, not a form error:', error.name);
      continue;
    }
    console.log(`show next to "${error.field}": ${error.message}`);
  }
}
```

Kết quả của `custom_error.mjs`:

```
welcome lan@example.com
show next to "email": email is not valid
a bug, not a form error: TypeError
```

- `field` cho nơi gọi biết hiển thị lỗi cạnh ô nào, khỏi phải phân tích chuỗi thông điệp.
- `instanceof` phân loại. Lần thứ ba, `register(undefined)` là bug của người gọi, và nó không bị báo nhầm thành lỗi nhập liệu.

### Giữ nguyên nhân

```javascript
function loadProfile(text) {
  try {
    return JSON.parse(text);
  } catch (error) {
    throw new Error('cannot load the profile of user 7', { cause: error });
  }
}

try {
  loadProfile('not json');
} catch (error) {
  console.log(error.message);
  console.log('because:', error.cause.name);
}
```

Kết quả của `cause.mjs`:

```
cannot load the profile of user 7
because: SyntaxError
```

Thông điệp mới nói **đang làm gì** thì hỏng; `cause` giữ chi tiết kỹ thuật. Khi không ai bắt, Node.js in cả hai.

## Cùng làm (We Do): tên mặc định

`findUser` ném `NotFoundError` khi không thấy. `userName` trả về `'Khách'` trong trường hợp đó, nhưng **chỉ** trong trường hợp đó:

```js
function userName(users, id) {
  try {
    return findUser(users, id).name;
  } catch (error) {
    if (____) {
      return 'Khách';
    }
    ____;
  }
}
```

Gợi ý: nếu `users` là `undefined` thì `findUser` cũng lỗi. Trả về `'Khách'` lúc đó có đúng không?

Đáp án (`we_do.mjs`):

```javascript
class NotFoundError extends Error {
  name = 'NotFoundError';
}

function findUser(users, id) {
  const user = users.find((candidate) => candidate.id === id);
  if (!user) {
    throw new NotFoundError(`no user with id ${id}`);
  }
  return user;
}

function userName(users, id) {
  try {
    return findUser(users, id).name;
  } catch (error) {
    if (error instanceof NotFoundError) {
      return 'Khách';
    }
    throw error;
  }
}

console.log(userName([{ id: 1, name: 'Lan' }], 1), userName([], 1));
```

```
Lan Khách
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `node --test you_do.test.mjs` (bài 033 dạy cách viết test này).

1. `parseAge(text)`: trả về số nguyên không âm, còn lại ném `RangeError`. Cẩn thận: `Number('')` bằng 0.
2. `tryAll(actions)`: chạy lần lượt tới khi có cái thành công. Tất cả đều lỗi thì ném `AggregateError` chứa mọi lỗi.
3. `withResource(open, use)`: mở, dùng, và **luôn** đóng.

```javascript
// module: solutions for the exercises
export function parseAge(text) {
  const age = Number(text);
  if (text.trim() === '' || !Number.isInteger(age) || age < 0) {
    throw new RangeError(`not a valid age: "${text}"`);
  }
  return age;
}

export function tryAll(actions) {
  const errors = [];
  for (const action of actions) {
    try {
      return action();
    } catch (error) {
      errors.push(error);
    }
  }
  throw new AggregateError(errors, 'every action failed');
}

export function withResource(open, use) {
  const resource = open();
  try {
    return use(resource);
  } finally {
    resource.close();
  }
}
```

# Lỗi hay gặp

```javascript
function saveQuietly(data) {
  try {
    data.items.push('new');
  } catch {
    // ignored
  }
  return 'saved';
}
console.log('empty catch says:', saveQuietly({}));

try {
  throw 'just text';
} catch (error) {
  console.log('thrown string has no message or stack:', error.message, error.stack);
}

function confusing() {
  try {
    return 'from try';
  } finally {
    return 'from finally';
  }
}
console.log(confusing());

try {
  setTimeout(() => console.log('the callback runs later, outside try'), 0);
} catch {
  console.log('never reached');
}
```

Kết quả của `misconceptions.mjs`:

```
empty catch says: saved
thrown string has no message or stack: undefined undefined
from finally
the callback runs later, outside try
```

1. **`catch` rỗng.** Hàm báo `saved` dù chưa lưu gì. Nếu thật sự muốn bỏ qua, chỉ bỏ qua đúng một loại lỗi và ghi rõ lý do.
2. **Ném chuỗi.** Không có `message`, không có `stack`, không biết lỗi từ đâu. Luôn ném `new Error(...)`.
3. **`return` trong `finally`.** Nó ghi đè kết quả, và nuốt cả lỗi. `finally` chỉ để dọn dẹp.
4. **Mong `try` bắt được lỗi trong callback chạy sau.** Khi callback chạy, khối `try` đã xong từ lâu. Bài 028 tới 030 xử lý chuyện này.

# Tóm tắt

- `throw` dừng hàm và đi ngược lên tới `catch` gần nhất.
- `finally` luôn chạy, dùng để dọn dẹp.
- Class lỗi riêng mang thêm dữ liệu, và giúp phân biệt lỗi lường trước với bug.
- Không xử lý được thì ném tiếp; thêm ngữ cảnh bằng `cause`.

Bài tiếp theo: `028-callbacks`, khi kết quả đến sau.
