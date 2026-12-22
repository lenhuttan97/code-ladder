---
title: "Mini-project: chuyển thư viện tiện ích sang TypeScript"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L3-senior/039-typescript-basics
  - tracks/nodejs/javascript/L3-senior/040-typescript-everyday-types
  - tracks/nodejs/javascript/L3-senior/041-typescript-generics
status: verified
scene3d: null
sources:
  - https://www.typescriptlang.org/tsconfig/#strict
  - https://www.typescriptlang.org/tsconfig/#noUncheckedIndexedAccess
  - https://www.typescriptlang.org/docs/handbook/utility-types.html
  - https://nodejs.org/api/test.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chuyển một module JavaScript sang TypeScript với `strict` bật.
2. Dùng kiểu để tìm ra lỗi thiết kế có sẵn trong code cũ.
3. Viết test cho những thứ kiểu không bắt được.
4. Phân biệt lỗi nào do `tsc` bắt, lỗi nào phải do test bắt.

# Giải thích

Một đội có file `utils.js` dùng khắp nơi. Nó "chạy tốt", cho tới khi nhìn kỹ. Ta chuyển nó sang TypeScript theo ba bước:

1. **Viết chữ ký trước**: hàm nhận gì, trả gì, khi nào không có kết quả?
2. **Bật kiểm tra chặt** và sửa tới khi `tsc` im lặng.
3. **Viết test** cho hành vi.

Bước 1 hay lộ ra câu hỏi mà code cũ né tránh.

## Thêm một tùy chọn: `noUncheckedIndexedAccess`

`strict` vẫn coi `items[0]` luôn có giá trị. Bật thêm `noUncheckedIndexedAccess` thì kiểu của nó là `T | undefined`, đúng với thực tế khi mảng rỗng.

Tùy chọn này nằm trong `tsconfig.json`; `package.json` và `check.sh` giống bài 039.

# Ví dụ

## Ví dụ mẫu (I Do)

### Code cũ và các lỗi của nó

`before/utils.js`:

```javascript
export function chunk(items, size) {
  const result = [];
  for (let i = 0; i < items.length; i += size) result.push(items.slice(i, i + size));
  return result;
}

export function sortBy(items, key) {
  return items.sort((a, b) => a[key] - b[key]);
}

export function pick(object, keys) {
  const result = {};
  for (const key of keys) result[key] = object[key];
  return result;
}

export function firstOr(items, fallback) {
  return items[0] || fallback;
}
```

`before_bugs.mjs` gọi nó theo cách rất bình thường:

```javascript
import { firstOr, pick, sortBy } from './before/utils.js';

const names = [{ name: 'Minh' }, { name: 'An' }];
console.log(sortBy(names, 'name').map((user) => user.name));
console.log(firstOr([0, 1], 99));
console.log(pick({ id: 1, name: 'Lan' }, ['naem']));
```

```
[ 'Minh', 'An' ]
99
{ naem: undefined }
```

1. `sortBy` theo tên không sắp gì: `'Minh' - 'An'` là `NaN`.
2. `firstOr([0, 1], 99)` trả 99, vì `0` là falsy.
3. `pick` với tên gõ nhầm tạo ra thuộc tính `undefined`.

Còn hai lỗi chưa thấy: `sortBy` **sửa** mảng của người gọi, và `chunk(items, 0)` lặp vô tận.

Bật kiểm tra trên chính file `.js` cho thấy mọi tham số đều chưa có kiểu (`check_before.sh`, 5 dòng đầu):

```
before/utils.js(1,23): error TS7006: Parameter 'items' implicitly has an 'any' type.
before/utils.js(1,30): error TS7006: Parameter 'size' implicitly has an 'any' type.
before/utils.js(7,24): error TS7006: Parameter 'items' implicitly has an 'any' type.
before/utils.js(7,31): error TS7006: Parameter 'key' implicitly has an 'any' type.
before/utils.js(8,22): error TS7006: Parameter 'a' implicitly has an 'any' type.
```

### Bản TypeScript

`utils.ts`:

```typescript
/** Split a list into parts of at most `size` items. */
export function chunk<T>(items: readonly T[], size: number): T[][] {
  if (!Number.isInteger(size) || size < 1) throw new RangeError(`size must be a positive integer, got ${size}`);
  const result: T[][] = [];
  for (let i = 0; i < items.length; i += size) result.push(items.slice(i, i + size));
  return result;
}

/** Return a sorted copy. The original list is not changed. */
export function sortBy<T>(items: readonly T[], getValue: (item: T) => string | number): T[] {
  return [...items].sort((a, b) => compare(getValue(a), getValue(b)));
}

function compare(a: string | number, b: string | number): number {
  if (typeof a === 'number' && typeof b === 'number') return a - b;
  return String(a).localeCompare(String(b));
}

/** Copy only the listed properties. */
export function pick<T extends object, K extends keyof T>(object: T, keys: readonly K[]): Pick<T, K> {
  const result = {} as Pick<T, K>;
  for (const key of keys) result[key] = object[key];
  return result;
}

/** The first item, or `fallback` when the list is empty. */
export function firstOr<T>(items: readonly T[], fallback: T): T {
  const [first] = items;
  return items.length === 0 ? fallback : (first as T);
}
```

Những quyết định đáng chú ý:

- `readonly T[]` ở tham số: `tsc` không cho gọi `items.sort()` nữa, nên lỗi sửa mảng của người gọi lộ ra. Bản mới sắp trên bản sao.
- `sortBy` nhận **hàm** lấy giá trị thay cho tên thuộc tính. Hàm này phải trả `string | number`, buộc ta viết `compare` cho cả hai loại.
- `pick` dùng `K extends keyof T` và trả `Pick<T, K>`, nên kết quả chỉ còn đúng các thuộc tính đã chọn.
- `firstOr` hỏi độ dài mảng, không hỏi giá trị.
- `chunk` từ chối `size` vô lý. Kiểu `number` không diễn tả được "số nguyên dương", nên phần này phải kiểm tra lúc chạy.

`{} as Pick<T, K>` là một phép ép kiểu, và chấp nhận được: object đang được điền dần, phạm vi chỉ vài dòng, và có test.

`demo.ts`:

```typescript
import { chunk, firstOr, pick, sortBy } from './utils.ts';

const users = [
  { id: 1, name: 'Minh', password: 'x' },
  { id: 2, name: 'An', password: 'y' },
];

console.log(sortBy(users, (user) => user.name).map((user) => user.name));
console.log(users.map((user) => pick(user, ['id', 'name'])));
console.log(firstOr([0, 1], 99), firstOr([], 99));
console.log(chunk([1, 2, 3], 2));
```

```
[ 'An', 'Minh' ]
[ { id: 1, name: 'Minh' }, { id: 2, name: 'An' } ]
0 99
[ [ 1, 2 ], [ 3 ] ]
```

`samples/wrong_calls.ts` gọi sai ba kiểu; `check_wrong_calls.sh` cho thấy cả ba bị chặn trước khi chạy:

```
samples/wrong_calls.ts(4,13): error TS2322: Type '"naem"' is not assignable to type '"id" | "name"'.
samples/wrong_calls.ts(5,16): error TS2345: Argument of type 'string' is not assignable to parameter of type '(item: { id: number; name: string; }) => string | number'.
samples/wrong_calls.ts(6,7): error TS2345: Argument of type 'string' is not assignable to parameter of type 'readonly unknown[]'.
```

### Test

```typescript
import assert from 'node:assert/strict';
import { test } from 'node:test';

import { chunk, firstOr, pick, sortBy } from './utils.ts';
import { omit, uniqueBy } from './you_do.ts';

test('chunk keeps every item once', () => {
  assert.deepEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]);
  assert.deepEqual(chunk([], 2), []);
});

test('chunk refuses a size that would loop forever', () => {
  for (const size of [0, -1, 1.5, NaN]) assert.throws(() => chunk([1], size), RangeError);
});

test('sortBy does not change its input', () => {
  const input = [{ n: 10 }, { n: 9 }];
  assert.deepEqual(sortBy(input, (item) => item.n), [{ n: 9 }, { n: 10 }]);
  assert.deepEqual(input, [{ n: 10 }, { n: 9 }]);
});

test('firstOr accepts falsy values', () => {
  assert.equal(firstOr([0], 5), 0);
  assert.equal(firstOr<string>([], 'none'), 'none');
});

test('pick and omit split an object', () => {
  const user = { id: 1, name: 'Lan', password: 'x' };
  assert.deepEqual(pick(user, ['id']), { id: 1 });
  assert.deepEqual(omit(user, ['password']), { id: 1, name: 'Lan' });
  assert.equal(user.password, 'x');
});

test('uniqueBy keeps the first of each key', () => {
  const items = [{ id: 1, v: 'a' }, { id: 2, v: 'b' }, { id: 1, v: 'c' }];
  assert.deepEqual(uniqueBy(items, (item) => item.id), items.slice(0, 2));
});
```

`node --test` chạy thẳng file `.ts`. Test tập trung vào thứ kiểu không nói được: thứ tự, không sửa đầu vào, giá trị falsy, số vô lý.

## Cùng làm (We Do): ai bắt lỗi này?

Điền `tsc` hoặc `test` vào từng dòng:

| Lỗi | Ai bắt |
|---|---|
| Gọi `pick(user, ['naem'])` | ____ |
| `sortBy` sắp giảm dần thay vì tăng dần | ____ |
| Quên trường hợp mảng rỗng trong `items[0].name` | ____ |
| `chunk` bỏ mất phần tử cuối | ____ |

Gợi ý: đáp án có nằm trong **chữ ký** của hàm không?

Đáp án: `tsc`, test, `tsc` (nhờ `noUncheckedIndexedAccess`), test. Kiểu nói về hình dạng; test nói về giá trị.

## Tự làm (You Do)

1. `omit(object, keys)`: ngược với `pick`. Kiểu trả về là gì?
2. `uniqueBy(items, getKey)`: giữ phần tử đầu tiên của mỗi khóa.
3. Lấy một file tiện ích trong project của bạn, đổi đuôi thành `.ts`, bật `strict`, và ghi lại mỗi lỗi `tsc` tìm được là lỗi thật hay chỉ thiếu chú thích.

Lời giải bài 1 và 2 (`you_do.ts`, có test trong `utils.test.ts`):

```typescript
/** Exercise 1: everything except the listed properties. */
export function omit<T extends object, K extends keyof T>(object: T, keys: readonly K[]): Omit<T, K> {
  const result = { ...object };
  for (const key of keys) delete (result as Partial<T>)[key];
  return result;
}

/** Exercise 2: keep the first item of each key. */
export function uniqueBy<T>(items: readonly T[], getKey: (item: T) => unknown): T[] {
  const seen = new Set<unknown>();
  return items.filter((item) => {
    const key = getKey(item);
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  });
}
```

# Lỗi hay gặp

## 1. Thêm `any` tới khi hết lỗi

`export function sortBy(items: any[], key: any): any[]` qua được `strict` mà giữ nguyên cả ba lỗi ở đầu bài.

Sửa: viết chữ ký generic. Bí thì dùng `unknown` và để `tsc` chỉ chỗ cần kiểm tra.

## 2. Giữ nguyên hành vi sai vì "chỉ thêm kiểu"

Khi chữ ký không viết được cho gọn, thường là do hàm làm việc khó hiểu, không phải do TypeScript.

Sửa: xem lại thiết kế, như đổi `key` thành `getValue`. Tách commit đổi hành vi khỏi commit thêm kiểu để người review dễ đọc.

## 3. Tắt `strict` vì quá nhiều lỗi

Tắt đi thì `null` và `undefined` không còn được kiểm tra, mà đó lại là nhóm lỗi hay gặp nhất.

Sửa: chuyển từng file một. File `.js` và `.ts` dùng chung được trong lúc chuyển.

# Tóm tắt

- Viết chữ ký trước; chỗ khó viết thường là chỗ thiết kế có vấn đề.
- `readonly` ở tham số ngăn sửa dữ liệu của người gọi.
- `noUncheckedIndexedAccess` nhắc rằng mảng có thể rỗng.
- `tsc` bắt lỗi hình dạng, test bắt lỗi hành vi. Cần cả hai.
- Giới hạn mà kiểu không diễn tả được thì kiểm tra lúc chạy.

Bài tiếp theo: `043-promise-combinators`, chạy nhiều Promise cùng lúc, đặt hạn giờ và hủy.
