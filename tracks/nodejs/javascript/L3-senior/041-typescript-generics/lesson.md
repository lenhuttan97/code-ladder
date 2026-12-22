---
title: "Generic: hàm giữ nguyên kiểu của thứ bạn đưa vào"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L3-senior/040-typescript-everyday-types
status: verified
scene3d: null
sources:
  - https://www.typescriptlang.org/docs/handbook/2/generics.html
  - https://www.typescriptlang.org/docs/handbook/2/keyof-types.html
  - https://www.typescriptlang.org/docs/handbook/utility-types.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết hàm generic thay cho `any` và giải thích thứ được giữ lại.
2. Ràng buộc kiểu bằng `extends` khi hàm cần một khả năng cụ thể.
3. Dùng `keyof` để chỉ nhận tên thuộc tính có thật.
4. Viết kiểu generic như `Result<T>` và lớp generic như `Stack<T>`.

# Giải thích

Hàm lấy phần tử cuối dùng được cho mảng chuỗi, mảng số, mảng gì cũng được. Khai báo tham số là `any[]` thì hàm quên mất phần tử thuộc kiểu gì, và từ đó trở đi không còn kiểm tra.

## Tham số kiểu

```typescript
function last<T>(items: readonly T[]): T | undefined
```

`T` là **tham số kiểu**: một tên tạm, được điền khi gọi hàm. Đưa `string[]` vào thì `T` là `string`, và kết quả là `string | undefined`. TypeScript tự điền, bạn ít khi phải viết `last<string>(...)`.

Giá trị của generic là **nối** đầu vào với đầu ra: cùng một `T` ở hai chỗ thì hai chỗ phải khớp nhau.

## Ràng buộc

Bên trong hàm, `T` có thể là bất cứ thứ gì, nên TypeScript không cho đụng tới thuộc tính nào. Cần thuộc tính `id` thì nói ra: `T extends { id: number }`.

`keyof T` là union các tên thuộc tính của `T`. `T[K]` là kiểu của thuộc tính `K`.

# Ví dụ

Kiểm tra kiểu bằng `check.sh` với `tsconfig.json` và `package.json` như bài 039.

## Ví dụ mẫu (I Do)

### `any` quên, generic nhớ

`demo.ts`:

```typescript
function lastAny(items: any[]): any {
  return items[items.length - 1];
}

function last<T>(items: readonly T[]): T | undefined {
  return items[items.length - 1];
}

const loose = lastAny(['pen', 'book']);
const exact = last(['pen', 'book']);

console.log(typeof loose, exact?.toUpperCase());
console.log(last([1, 2, 3])?.toFixed(1), last([]));
```

```
string BOOK
3.0 undefined
```

`loose` có kiểu `any`: gõ `loose.toUppercase()` sai chính tả cũng không ai báo. `exact` có kiểu `string | undefined`, nên phải viết `?.`, và chỉ có phương thức của chuỗi.

### Ràng buộc và `keyof`

`constraints.ts`:

```typescript
interface HasId {
  id: number;
}

function indexById<T extends HasId>(items: readonly T[]): Map<number, T> {
  return new Map(items.map((item) => [item.id, item]));
}

function pluck<T, K extends keyof T>(items: readonly T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}

const users = [
  { id: 1, name: 'Lan', age: 20 },
  { id: 2, name: 'Minh', age: 25 },
];

console.log(indexById(users).get(2)?.name);
console.log(pluck(users, 'name'), pluck(users, 'age'));
```

```
Minh
[ 'Lan', 'Minh' ] [ 20, 25 ]
```

- `indexById` trả `Map<number, T>`, không phải `Map<number, HasId>`. Nhờ vậy lấy ra vẫn còn `name`.
- `pluck(users, 'name')` cho `string[]`, `pluck(users, 'age')` cho `number[]`. Kiểu kết quả đi theo tên thuộc tính.

Dùng sai thì sao? `samples/misuse.ts`:

```typescript
function last<T>(items: readonly T[]): T | undefined {
  return items[items.length - 1];
}

function pluck<T, K extends keyof T>(items: readonly T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}

last(['pen']).toUpperCase();
last([1, 2])?.toUpperCase();
pluck([{ id: 1, name: 'Lan' }], 'email');
```

```
samples/misuse.ts(9,1): error TS2532: Object is possibly 'undefined'.
samples/misuse.ts(10,15): error TS2339: Property 'toUpperCase' does not exist on type 'number'.
samples/misuse.ts(11,33): error TS2345: Argument of type '"email"' is not assignable to parameter of type '"id" | "name"'.
```

Dòng cuối là lỗi gõ nhầm tên thuộc tính. Với JavaScript, nó âm thầm cho `[undefined]`.

### Kiểu generic: `Result`

`result.ts` trả lỗi như một giá trị, thay vì ném:

```typescript
type Result<T, E = string> =
  | { ok: true; value: T }
  | { ok: false; error: E };

function parsePrice(text: string): Result<number> {
  const value = Number(text);
  if (text.trim() === '' || Number.isNaN(value)) return { ok: false, error: `not a price: ${text}` };
  return { ok: true, value };
}

function mapResult<T, U, E>(result: Result<T, E>, change: (value: T) => U): Result<U, E> {
  return result.ok ? { ok: true, value: change(result.value) } : result;
}

for (const text of ['12', 'abc']) {
  const label = mapResult(parsePrice(text), (price) => `${price * 2} VND`);
  console.log(label.ok ? label.value : label.error);
}
```

```
24 VND
not a price: abc
```

`Result<T, E = string>` có giá trị mặc định cho `E`. `mapResult` đổi `T` thành `U` mà giữ nguyên lỗi.

## Cùng làm (We Do): gom nhóm

```typescript
function groupBy<T, K>(items: readonly ____[], getKey: (item: ____) => ____): Map<____, ____[]> {
  const groups = new Map<K, T[]>();
  for (const item of items) {
    const key = getKey(item);
    const group = groups.get(key);
    if (group) group.push(item);
    else groups.set(key, [item]);
  }
  return groups;
}
```

Gợi ý: có hai thứ chưa biết, kiểu phần tử và kiểu khóa. Thứ nào do `getKey` quyết định?

Đáp án (`we_do.ts`):

```typescript
function groupBy<T, K>(items: readonly T[], getKey: (item: T) => K): Map<K, T[]> {
  const groups = new Map<K, T[]>();
  for (const item of items) {
    const key = getKey(item);
    const group = groups.get(key);
    if (group) group.push(item);
    else groups.set(key, [item]);
  }
  return groups;
}

const words = ['pen', 'book', 'cup'];
console.log(groupBy(words, (word) => word.length));
```

```
Map(2) { 3 => [ 'pen', 'cup' ], 4 => [ 'book' ] }
```

## Tự làm (You Do)

1. `longest(a, b)`: trả cái dài hơn, dùng được cho cả chuỗi lẫn mảng.
2. Lớp `Stack<T>` có `push`, `pop`, `size`. `pop` trên stack rỗng trả gì?
3. `update(current, changes)`: trả bản sao với vài thuộc tính được thay. Người gọi chỉ đưa những thuộc tính muốn đổi.

Lời giải (`you_do.ts`):

```typescript
function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}

class Stack<T> {
  #items: T[] = [];

  push(item: T): void {
    this.#items.push(item);
  }

  pop(): T | undefined {
    return this.#items.pop();
  }

  get size(): number {
    return this.#items.length;
  }
}

interface Settings {
  theme: string;
  fontSize: number;
}

function update<T extends object>(current: T, changes: Partial<T>): T {
  return { ...current, ...changes };
}

console.log(longest('pen', 'book'), longest([1, 2, 3], [4]));
const stack = new Stack<string>();
stack.push('a');
console.log(stack.pop(), stack.pop(), stack.size);
const settings: Settings = { theme: 'light', fontSize: 14 };
console.log(update(settings, { theme: 'dark' }), settings.theme);
```

`Partial<T>` có sẵn trong TypeScript, biến mọi thuộc tính thành tùy chọn.

# Lỗi hay gặp

## 1. Dùng thuộc tính mà không ràng buộc

`samples/no_constraint.ts`:

```typescript
function longest<T>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}
```

```
samples/no_constraint.ts(2,12): error TS2339: Property 'length' does not exist on type 'T'.
samples/no_constraint.ts(2,24): error TS2339: Property 'length' does not exist on type 'T'.
```

Vì sao: `T` có thể là số, mà số không có `length`.

Sửa: `T extends { length: number }`.

## 2. Generic chỉ để giấu một phép ép kiểu

```typescript
function parseAs<T>(text: string): T {
  return JSON.parse(text) as T;
}

const user = parseAs<{ name: string }>('{"title": "Lan"}');
console.log(user.name);
```

```
undefined
```

`tsc` không báo gì, nhưng `user.name` là `undefined`.

Vì sao: `T` chỉ xuất hiện ở kết quả, không có gì ở đầu vào để suy ra. Đây thực chất là `as` khoác áo generic.

Sửa: trả `unknown`, rồi kiểm tra bằng type guard của bài 040.

## 3. Thêm tham số kiểu không cần thiết

`function print<T>(value: T): void` không nối gì với gì. Viết `value: unknown` rõ hơn. Mẹo: `T` chỉ xuất hiện **một lần** trong chữ ký thì thường là thừa.

# Tóm tắt

- Generic nối kiểu đầu vào với kiểu đầu ra; `any` thì làm mất kiểu.
- `extends` nói hàm cần `T` có những gì.
- `keyof T` và `T[K]` bắt lỗi gõ nhầm tên thuộc tính.
- `T` chỉ xuất hiện một lần là dấu hiệu nên bỏ.
- Generic không kiểm tra dữ liệu lúc chạy.

Bài tiếp theo: `042-project-typed-utils`, chuyển một thư viện JavaScript nhỏ sang TypeScript.
