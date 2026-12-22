---
title: "Kiểu thường dùng: union, thu hẹp kiểu, trạng thái không thể sai"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L3-senior/039-typescript-basics
status: verified
scene3d: null
sources:
  - https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
  - https://www.typescriptlang.org/docs/handbook/2/narrowing.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô tả giá trị có nhiều dạng bằng union và kiểm tra dạng trước khi dùng.
2. Thiết kế kiểu để trạng thái vô lý không viết ra được.
3. Để `tsc` báo khi quên xử lý một trường hợp mới.
4. Kiểm tra dữ liệu từ bên ngoài bằng type guard.

# Giải thích

Bài 039 cho mỗi giá trị một kiểu. Thực tế có những giá trị thuộc **một trong vài** dạng: mã đơn là số hoặc chuỗi; thanh toán bằng tiền mặt, thẻ hoặc chuyển khoản.

## Union và thu hẹp kiểu

`string | number` đọc là "chuỗi hoặc số". TypeScript chỉ cho làm những việc đúng với **mọi** khả năng. Muốn làm việc riêng của chuỗi, phải kiểm tra trước:

```typescript
if (typeof id === 'number') { /* id is a number here */ }
```

Sau phép kiểm tra, TypeScript thu lại còn một khả năng. Việc này gọi là **narrowing** (thu hẹp kiểu).

## Union có nhãn

Khi các dạng là object, cho mỗi dạng một thuộc tính chung có giá trị cố định, như `kind: 'cash'`. Đó là **discriminated union**. Kiểm tra `kind` là biết ngay object có những thuộc tính nào.

## `interface` hay `type`?

`interface` đặt tên cho hình dạng object. `type` đặt tên cho kiểu bất kỳ, kể cả union. Với object thường, hai cách gần như nhau; chọn một và dùng thống nhất. Với union thì phải dùng `type`.

# Ví dụ

Kiểm tra kiểu bằng `check.sh` với `tsconfig.json` và `package.json` như bài 039.

## Ví dụ mẫu (I Do)

### Thu hẹp kiểu cơ bản

`narrowing.ts`:

```typescript
type Id = string | number;

function formatId(id: Id): string {
  if (typeof id === 'number') {
    return id.toString().padStart(4, '0');
  }
  return id.trim().toUpperCase();
}

function firstWord(text: string | null): string {
  if (text === null) return '(none)';
  return text.split(' ')[0] ?? '';
}

console.log(formatId(7), formatId(' ab1 '));
console.log(firstWord('hello world'), firstWord(null), JSON.stringify(firstWord('')));
```

```
0007 AB1
hello (none) ""
```

Trong nhánh `if`, `id` là số nên có `toString`. Sau nhánh đó, chỉ còn chuỗi, nên gọi được `trim`.

### Thanh toán: ba dạng, ba bộ dữ liệu

`demo.ts`:

```typescript
type Payment =
  | { kind: 'cash'; received: number }
  | { kind: 'card'; last4: string }
  | { kind: 'transfer'; bank: string; reference: string };

function describe(payment: Payment): string {
  switch (payment.kind) {
    case 'cash':
      return `cash, received ${payment.received}`;
    case 'card':
      return `card ending in ${payment.last4}`;
    case 'transfer':
      return `${payment.bank} transfer ${payment.reference}`;
    default:
      return assertNever(payment);
  }
}

function assertNever(value: never): never {
  throw new Error(`unexpected value: ${JSON.stringify(value)}`);
}

console.log(describe({ kind: 'cash', received: 50 }));
console.log(describe({ kind: 'card', last4: '4242' }));
```

```
cash, received 50
card ending in 4242
```

- Không thể tạo thanh toán tiền mặt có số thẻ: kiểu không cho phép.
- Trong `case 'card'`, chỉ `last4` tồn tại; gõ `payment.bank` là lỗi.
- `assertNever` nhận kiểu `never`, tức "không còn khả năng nào". Xử lý đủ ba dạng thì `payment` ở nhánh `default` đúng là `never`.

Một năm sau có thêm phiếu quà tặng. `samples/new_kind.ts` thêm dạng `voucher` mà quên sửa `describe`:

```
samples/new_kind.ts(13,26): error TS2345: Argument of type '{ kind: "voucher"; code: string; }' is not assignable to parameter of type 'never'.
```

`tsc` chỉ ra đúng hàm còn thiếu. Trong project lớn, đây là danh sách việc cần làm.

### So với một túi thuộc tính tùy chọn

`samples/optional_bag.ts` mô tả cùng thứ đó bằng thuộc tính `?`:

```typescript
interface Payment {
  kind: 'cash' | 'card';
  received?: number;
  last4?: string;
}

const nonsense: Payment = { kind: 'cash', last4: '4242' };

function label(payment: Payment): string {
  return payment.kind === 'card' ? payment.last4.padStart(8, '*') : 'cash';
}

label(nonsense);
```

```
samples/optional_bag.ts(10,36): error TS18048: 'payment.last4' is possibly 'undefined'.
```

`nonsense` là tiền mặt có số thẻ, và `tsc` không phàn nàn. Còn ở hàm `label`, dù đã kiểm tra `kind`, `last4` vẫn có thể là `undefined`. Kiểu này không nói lên mối quan hệ giữa các thuộc tính.

### Dữ liệu từ ngoài: type guard

`JSON.parse` trả `any`. Gán vào `unknown` để buộc mình kiểm tra (`guard.ts`):

```typescript
interface User {
  id: number;
  name: string;
}

function isUser(value: unknown): value is User {
  return (
    typeof value === 'object' && value !== null &&
    'id' in value && typeof value.id === 'number' &&
    'name' in value && typeof value.name === 'string'
  );
}

for (const text of ['{"id": 1, "name": "Lan"}', '{"id": "1"}', 'null']) {
  const data: unknown = JSON.parse(text);
  console.log(isUser(data) ? `user ${data.name}` : 'not a user');
}
```

```
user Lan
not a user
not a user
```

`value is User` báo cho TypeScript: hàm trả `true` thì coi `value` là `User`. TypeScript tin bạn, nên phép kiểm tra bên trong phải đúng.

## Cùng làm (We Do): trạng thái tải dữ liệu

Màn hình có ba trạng thái. Điền chỗ trống:

```typescript
type LoadState =
  | { status: 'loading' }
  | { status: 'success'; ____ }
  | { status: 'error'; ____ };

function render(state: LoadState): string {
  if (state.status === '____') return 'Loading...';
  if (state.status === 'error') return `Error: ${state.____}`;
  return state.items.length === 0 ? 'Nothing here' : state.items.join(', ');
}
```

Gợi ý: trạng thái nào có danh sách, trạng thái nào có thông báo? Vì sao dòng cuối dùng được `state.items` mà không cần `if`?

Đáp án (`we_do.ts`):

```typescript
type LoadState =
  | { status: 'loading' }
  | { status: 'success'; items: string[] }
  | { status: 'error'; message: string };

function render(state: LoadState): string {
  if (state.status === 'loading') return 'Loading...';
  if (state.status === 'error') return `Error: ${state.message}`;
  return state.items.length === 0 ? 'Nothing here' : state.items.join(', ');
}

console.log(render({ status: 'loading' }));
console.log(render({ status: 'success', items: [] }));
console.log(render({ status: 'success', items: ['pen', 'book'] }));
console.log(render({ status: 'error', message: 'offline' }));
```

```
Loading...
Nothing here
pen, book
Error: offline
```

Nếu dùng ba biến `isLoading`, `items`, `error` riêng rẽ thì có thể vừa đang tải vừa có lỗi. Union không cho tổ hợp đó tồn tại.

## Tự làm (You Do)

1. `area(shape)` cho hình tròn và hình chữ nhật, dùng union có nhãn.
2. `toList(value)`: nhận một chuỗi hoặc một mảng chuỗi, luôn trả mảng.
3. Có mảng `SIZES`. Suy ra `type Size` từ mảng, không gõ lại các giá trị, và viết type guard `isSize(text)`.

Lời giải (`you_do.ts`):

```typescript
type Shape =
  | { kind: 'circle'; radius: number }
  | { kind: 'rectangle'; width: number; height: number };

function area(shape: Shape): number {
  return shape.kind === 'circle' ? Math.PI * shape.radius ** 2 : shape.width * shape.height;
}

function toList(value: string | string[]): string[] {
  return Array.isArray(value) ? value : [value];
}

const SIZES = ['small', 'medium', 'large'] as const;
type Size = (typeof SIZES)[number];

function isSize(text: string): text is Size {
  return (SIZES as readonly string[]).includes(text);
}

console.log(area({ kind: 'circle', radius: 1 }).toFixed(2), area({ kind: 'rectangle', width: 2, height: 3 }));
console.log(toList('a'), toList(['a', 'b']));
console.log(isSize('medium'), isSize('huge'));
```

Ở bài 3, `as const` giữ các giá trị cụ thể thay vì nới thành `string[]`. `(typeof SIZES)[number]` lấy kiểu của một phần tử bất kỳ.

# Lỗi hay gặp

## 1. Dùng phương thức của một dạng khi chưa kiểm tra

`samples/union.ts`:

```typescript
function shout(value: string | number): string {
  return value.toUpperCase();
}

type Size = 'small' | 'large';
const picked = { size: 'small' };
const size: Size = picked.size;

shout('a');
```

```
samples/union.ts(2,16): error TS2339: Property 'toUpperCase' does not exist on type 'string | number'.
  Property 'toUpperCase' does not exist on type 'number'.
samples/union.ts(7,7): error TS2322: Type 'string' is not assignable to type 'Size'.
```

Vì sao: dòng đầu chỉ có chuỗi mới có `toUpperCase`. Dòng sau: `{ size: 'small' }` được suy luận thành `size: string`, vì thuộc tính có thể bị gán lại.

Sửa: thu hẹp trước khi dùng. Với trường hợp sau, ghi `const picked: { size: Size } = ...` hoặc thêm `as const`.

## 2. Kiểm tra bằng `if (!value)` làm mất số 0

```typescript
function showStock(quantity: number | undefined): string {
  if (!quantity) return 'unknown';
  return `${quantity} left`;
}

function showStockFixed(quantity: number | undefined): string {
  if (quantity === undefined) return 'unknown';
  return `${quantity} left`;
}

console.log(showStock(0), '|', showStockFixed(0));
```

```
unknown | 0 left
```

Vì sao: `0` và `''` cũng là falsy. TypeScript không báo, vì thu hẹp theo kiểu thì vẫn đúng.

Sửa: so sánh rõ với `undefined` hoặc `null`.

## 3. Dùng `as` để ép

`data as User` không kiểm tra gì. Dữ liệu sai vẫn đi tiếp và gây lỗi ở chỗ khác.

Sửa: viết type guard tại nơi dữ liệu đi vào.

# Tóm tắt

- Union mô tả "một trong các dạng"; thu hẹp trước khi dùng.
- Union có nhãn làm trạng thái vô lý không viết ra được.
- `assertNever` khiến `tsc` nhắc khi thêm dạng mới.
- Dữ liệu ngoài là `unknown` cho tới khi được kiểm tra.
- So với `undefined` một cách rõ ràng, đừng dựa vào falsy.

Bài tiếp theo: `041-typescript-generics`, hàm giữ nguyên kiểu của thứ được đưa vào.
