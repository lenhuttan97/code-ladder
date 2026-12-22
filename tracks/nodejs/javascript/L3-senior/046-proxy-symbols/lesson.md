---
title: "Proxy, Reflect và Symbol: xen vào hành vi của object"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L2-mid/023-prototypes
  - tracks/nodejs/javascript/L2-mid/035-iterators-generators
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng `Proxy` để kiểm tra hoặc ghi lại mỗi lần đọc, ghi thuộc tính.
2. Giải thích vì sao trong bẫy nên gọi `Reflect` và phải trả kết quả của nó.
3. Tạo khóa không đụng hàng bằng `Symbol`.
4. Cho object của mình chạy được với `for...of` và template string.

# Giải thích

Gõ nhầm `settings.tehme` cho `undefined`, không ai báo. Gán `user.age = -1` cũng trót lọt. Muốn object tự phản ứng, ta cần xen vào giữa.

## Proxy

`new Proxy(target, handler)` tạo một object đứng trước `target`. Mỗi thao tác đi qua `handler`, và mỗi hàm trong đó gọi là một **bẫy** (trap):

| Thao tác | Bẫy |
|---|---|
| `p.x` | `get` |
| `p.x = 1` | `set` |
| `'x' in p` | `has` |
| `delete p.x` | `deleteProperty` |

Thao tác không có bẫy thì đi thẳng tới `target`.

## Reflect

`Reflect.get`, `Reflect.set` làm đúng việc mặc định của từng thao tác. Trong bẫy, ta thêm phần riêng rồi gọi `Reflect` cho phần còn lại.

## Symbol

`Symbol('mô tả')` tạo một giá trị duy nhất. Dùng làm khóa thì không trùng với khóa của ai, kể cả khi mô tả giống nhau.

JavaScript có sẵn vài symbol đặc biệt, gọi là **well-known symbol**. Object có phương thức `[Symbol.iterator]` thì dùng được trong `for...of`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Cấu hình biết phàn nàn

`demo.mjs`:

```javascript
const settings = new Proxy({ theme: 'light' }, {
  get(target, key, receiver) {
    if (typeof key === 'string' && !Reflect.has(target, key)) {
      throw new ReferenceError(`unknown setting: ${key}`);
    }
    return Reflect.get(target, key, receiver);
  },
  set(target, key, value, receiver) {
    console.log(`${String(key)}: ${target[key]} -> ${value}`);
    return Reflect.set(target, key, value, receiver);
  },
});

settings.theme = 'dark';
console.log(settings.theme);
try {
  settings.tehme;
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
```

```
theme: light -> dark
dark
ReferenceError: unknown setting: tehme
```

- Bẫy `get` chỉ kiểm tra khóa kiểu chuỗi. Khi in object, Node.js và JavaScript tự hỏi vài khóa symbol; ném lỗi ở đó sẽ làm hỏng cả `console.log`.
- `Reflect.has` thấy cả thuộc tính kế thừa, nên `settings.toString` vẫn dùng được.
- Bẫy `set` trả kết quả của `Reflect.set`, là `true` khi ghi thành công.

### Symbol

`symbols.mjs`:

```javascript
const internalId = Symbol('internalId');
const user = { name: 'Lan', [internalId]: 42 };

console.log(Object.keys(user), JSON.stringify(user));
console.log(user[internalId], Symbol('internalId') === internalId);
console.log(Object.getOwnPropertySymbols(user));

const money = {
  amount: 5,
  [Symbol.toPrimitive](hint) {
    return hint === 'number' ? this.amount : `${this.amount} USD`;
  },
};
console.log(`${money}`, +money);

const range = {
  *[Symbol.iterator]() {
    yield* [1, 2, 3];
  },
};
console.log([...range]);
```

```
[ 'name' ] {"name":"Lan"}
42 false
[ Symbol(internalId) ]
5 USD 5
[ 1, 2, 3 ]
```

- `Object.keys` và `JSON.stringify` bỏ qua khóa symbol. Nhưng nó **không** bí mật: `getOwnPropertySymbols` vẫn thấy. Muốn giấu thật thì dùng trường `#private`.
- Hai symbol cùng mô tả vẫn khác nhau.
- `Symbol.toPrimitive` quyết định object thành chuỗi hay số ra sao.

## Cùng làm (We Do): kiểm tra khi gán

```javascript
export function validated(target, rules) {
  return new Proxy(target, {
    set(object, key, value, receiver) {
      const rule = rules[____];
      if (rule && !rule(____)) throw new TypeError(`invalid ${String(key)}: ${value}`);
      return Reflect.____(object, key, value, receiver);
    },
  });
}
```

Gợi ý: thuộc tính không có luật thì sao? Quên `return` ở dòng cuối sẽ gây ra gì?

Đáp án (`weDo.mjs`):

```javascript
export function validated(target, rules) {
  return new Proxy(target, {
    set(object, key, value, receiver) {
      const rule = rules[key];
      if (rule && !rule(value)) throw new TypeError(`invalid ${String(key)}: ${value}`);
      return Reflect.set(object, key, value, receiver);
    },
  });
}

const user = validated({ name: 'Lan', age: 20 }, {
  age: (value) => Number.isInteger(value) && value >= 0,
});
user.age = 21;
try {
  user.age = -1;
} catch (error) {
  console.log(error.message, '| still', user.age);
}
```

```
invalid age: -1 | still 21
```

## Tự làm (You Do)

1. `readOnly(target)`: không ai sửa được, kể cả object lồng bên trong.
2. `observe(target, onChange)`: gọi `onChange` với đường dẫn, như `'user.name'`, mỗi khi có thay đổi.
3. Lớp `Playlist` dùng được với `for...of`, và `String(list)` cho biết có bao nhiêu bài.

Lời giải (`youDo.mjs`, kiểm tra bằng `proxy.test.mjs`):

```javascript
/** Exercise 1: a view that cannot be changed, also deep inside. */
export function readOnly(target) {
  const refuse = () => { throw new TypeError('this object is read-only'); };
  return new Proxy(target, {
    get(object, key, receiver) {
      const value = Reflect.get(object, key, receiver);
      return typeof value === 'object' && value !== null ? readOnly(value) : value;
    },
    set: refuse,
    deleteProperty: refuse,
    defineProperty: refuse,
  });
}

/** Exercise 2: call onChange with the path of every change. */
export function observe(target, onChange, path = []) {
  return new Proxy(target, {
    get(object, key, receiver) {
      const value = Reflect.get(object, key, receiver);
      const isPlain = typeof value === 'object' && value !== null;
      return isPlain ? observe(value, onChange, [...path, key]) : value;
    },
    set(object, key, value, receiver) {
      const done = Reflect.set(object, key, value, receiver);
      onChange([...path, key].join('.'), value);
      return done;
    },
  });
}

/** Exercise 3: a class whose objects work in for...of and in template strings. */
export class Playlist {
  #songs = [];

  add(song) {
    this.#songs.push(song);
    return this;
  }

  *[Symbol.iterator]() {
    yield* this.#songs;
  }

  get [Symbol.toStringTag]() {
    return `Playlist(${this.#songs.length})`;
  }
}
```

Ở bài 1 và 2, proxy cho object bên trong được tạo **khi đọc tới**. Vì vậy `view.inner === view.inner` là `false`. Thư viện thật giữ một `WeakMap` để trả lại cùng một proxy.

# Lỗi hay gặp

## 1. Bẫy `set` không trả `true`

```javascript
const user = new Proxy({}, {
  set(target, key, value) {
    target[key] = value;
  },
});
try {
  user.name = 'Lan';
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
```

```
TypeError: 'set' on proxy: trap returned falsish for property 'name'
```

Vì sao: không `return` là trả `undefined`, và JavaScript hiểu là "không ghi được". Module luôn ở strict mode nên ném lỗi. Giá trị thật ra **đã** được ghi, nên càng khó hiểu.

Sửa: `return Reflect.set(...)`.

## 2. Bọc lớp có trường private

```javascript
class Counter {
  #count = 0;
  add() { return ++this.#count; }
}

const plain = new Proxy(new Counter(), {});
try {
  plain.add();
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}

const bound = new Proxy(new Counter(), {
  get(target, key) {
    const value = Reflect.get(target, key, target);
    return typeof value === 'function' ? value.bind(target) : value;
  },
});
console.log(bound.add(), bound.add());
```

```
TypeError: Cannot read private member #count from an object whose class did not declare it
1 2
```

Vì sao: `plain.add()` chạy với `this` là proxy, mà proxy không có `#count`. `Map`, `Set`, `Date` cũng gặp chuyện tương tự.

Sửa: gắn phương thức với `target` như bản `bound`, hoặc đừng dùng proxy cho lớp đó.

## 3. Quên `receiver`

```javascript
const base = { first: 'Lan', get label() { return `user ${this.first}`; } };
const without = new Proxy(base, { get: (target, key) => target[key] });
const withReceiver = new Proxy(base, { get: (target, key, receiver) => Reflect.get(target, key, receiver) });

console.log(Object.create(without, { first: { value: 'Minh' } }).label);
console.log(Object.create(withReceiver, { first: { value: 'Minh' } }).label);
```

```
user Lan
user Minh
```

Vì sao: `target[key]` chạy getter với `this` là `target`, bỏ qua object đang kế thừa từ proxy.

Sửa: truyền `receiver` cho `Reflect.get`.

## 4. Dùng proxy khi một hàm là đủ

Người đọc thấy `user.age = -1` sẽ không ngờ dòng đó ném lỗi. Mỗi lần đọc qua proxy cũng chậm hơn đọc thẳng.

Sửa: ưu tiên phương thức rõ ràng như `user.setAge(-1)`. Để proxy cho thư viện, nơi không biết trước tên thuộc tính.

# Tóm tắt

- Proxy đặt bẫy vào các thao tác trên object.
- Trong bẫy, gọi `Reflect` với `receiver` và trả kết quả của nó.
- Symbol là khóa không đụng hàng, nhưng không bí mật.
- `Symbol.iterator` cho object chạy với `for...of`.
- Proxy không hợp với trường `#private`, và nên là lựa chọn cuối.

Bài tiếp theo: `047-project-mini-event-lib`, tự viết thư viện sự kiện có kiểu.
