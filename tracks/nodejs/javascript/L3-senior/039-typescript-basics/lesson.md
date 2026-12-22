---
title: "TypeScript căn bản: bắt lỗi kiểu trước khi chạy"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L2-mid/026-es-modules
  - tracks/nodejs/javascript/L2-mid/038-project-log-parser
status: verified
scene3d: null
sources:
  - https://www.typescriptlang.org/docs/handbook/2/basic-types.html
  - https://nodejs.org/api/typescript.html
  - https://www.typescriptlang.org/tsconfig/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Thêm kiểu cho tham số, kết quả hàm và object.
2. Chạy thẳng file `.ts` bằng Node.js và kiểm tra kiểu bằng `tsc`.
3. Giải thích vì sao code sai kiểu vẫn chạy được.
4. Đọc một thông báo lỗi của `tsc` và tìm đúng chỗ sửa.

# Giải thích

Trong JavaScript, gõ nhầm tên thuộc tính cho `undefined`, và lỗi chỉ lộ khi code chạy tới đó. **TypeScript** là JavaScript cộng thêm chú thích kiểu. Một công cụ tên `tsc` đọc các chú thích và báo lỗi mà
không cần chạy chương trình.

## Hai việc tách rời

| Việc | Công cụ | Làm gì với kiểu |
|---|---|---|
| Chạy | `node file.ts` | **Xóa** chú thích rồi chạy phần JavaScript còn lại |
| Kiểm tra | `tsc --noEmit` | Đọc chú thích, báo lỗi, không tạo file |

Node.js 22.18 trở lên và 24 chạy được `.ts` ngay, không cần cờ. Nó **không** kiểm tra kiểu. Muốn được bảo vệ, bạn phải chạy cả `tsc`, thường là trong trình soạn thảo và trong CI.

## Cú pháp cần biết

- `price: number`: tham số hoặc biến có kiểu.
- `function f(...): string`: kiểu trả về đứng sau dấu ngoặc.
- `number[]`: mảng số.
- `interface`: đặt tên cho hình dạng của một object.
- `tags?: string[]`: thuộc tính có thể vắng mặt.

Kiểu viết thường: `string`, `number`, `boolean`. Đừng dùng `String`, `Number` viết hoa.

## Suy luận kiểu

TypeScript tự đoán kiểu từ giá trị gán ban đầu, nên không cần chú thích mọi biến. Quy tắc dễ theo: ghi kiểu cho **tham số và kết quả của hàm**, để TypeScript lo phần còn lại.

# Ví dụ

Cấu hình `tsconfig.json`, theo gợi ý của tài liệu Node.js:

```json
{
  "compilerOptions": {
    "strict": true,
    "noEmit": true,
    "target": "esnext",
    "module": "nodenext",
    "allowImportingTsExtensions": true,
    "erasableSyntaxOnly": true,
    "verbatimModuleSyntax": true,
    "types": []
  },
  "include": ["*.ts"],
  "exclude": ["*.test.ts"]
}
```

`strict` bật các kiểm tra quan trọng. `erasableSyntaxOnly` cấm những cú pháp mà Node.js không xóa được. `verbatimModuleSyntax` buộc ghi rõ `import type` khi chỉ nhập kiểu. File `package.json` có `"type": "module"` để dùng `import`.

`check.sh` gọi `tsc` qua `npx`, không cần cài vào máy:

```bash
# Type-check without writing any .js file. Without arguments: check the finished examples.
npx --yes -p typescript@7.1.2 tsc --project "${1:-tsconfig.json}" && echo "no type errors"
```

## Ví dụ mẫu (I Do): giỏ hàng

`demo.ts`:

```typescript
interface Product {
  name: string;
  price: number;
  tags?: string[];
}

function totalPrice(products: Product[], discount: number = 0): number {
  const sum = products.reduce((total, product) => total + product.price, 0);
  return sum * (1 - discount);
}

const cart: Product[] = [
  { name: 'Pen', price: 5 },
  { name: 'Book', price: 30, tags: ['paper'] },
];

console.log(totalPrice(cart));
console.log(totalPrice(cart, 0.1));
```

```
35
31.5
```

- `Product` mô tả đúng những gì hàm cần. Object thiếu `price` sẽ bị báo ngay tại dòng tạo nó.
- `discount: number = 0` vừa có kiểu vừa có giá trị mặc định, nên gọi thiếu cũng được.
- `total` và `product` trong `reduce` không cần ghi kiểu, vì TypeScript biết từ `products`.

Các file cố ý sai nằm trong `samples/`, mỗi file có một `tsconfig` riêng để không làm hỏng lần kiểm tra chung.

Giờ gọi sai ba kiểu (`samples/cart.ts`):

```typescript
function totalPrice(prices: number[], discount: number): number {
  return prices.reduce((total, price) => total + price, 0) * (1 - discount);
}

console.log(totalPrice([5, 30], '0.1'));
console.log(totalPrice([5, 30]));
console.log(totalPrice([5, 30], 0.1).toUppercase());
```

```
samples/cart.ts(5,33): error TS2345: Argument of type 'string' is not assignable to parameter of type 'number'.
samples/cart.ts(6,13): error TS2554: Expected 2 arguments, but got 1.
samples/cart.ts(7,38): error TS2339: Property 'toUppercase' does not exist on type 'number'.
```

Đọc thông báo: `file(dòng,cột): mã lỗi: nội dung`. Câu "Argument of type X is not assignable to parameter of type Y" nghĩa là đưa X vào chỗ cần Y.

`infer.ts` cho thấy kiểu được suy luận, không có chú thích nào:

```typescript
const count = 3;
let label = 'pen';
const doubled = [1, 2, 3].map((n) => n * 2);

console.log(count + 1, label.toUpperCase(), doubled);
```

`samples/infer.ts` thử phá các kiểu đó:

```typescript
let label = 'pen';
label = 5;

const doubled = [1, 2, 3].map((n) => n * 2);
const first: string = doubled[0];
```

```
samples/infer.ts(2,1): error TS2322: Type 'number' is not assignable to type 'string'.
samples/infer.ts(5,7): error TS2322: Type 'number' is not assignable to type 'string'.
```

## Cùng làm (We Do): email có thể thiếu

```typescript
interface User {
  name: ____;
  age: ____;
  email____: string;
}

function describe(user: ____): ____ {
  const contact = user.email ?? 'no email';
  return `${user.name} (${user.age}), ${contact}`;
}
```

Gợi ý: người dùng thứ nhất không có `email`, và code vẫn phải qua kiểm tra. Ký hiệu nào nói "có thể vắng mặt"?

Đáp án (`we_do.ts`):

```typescript
interface User {
  name: string;
  age: number;
  email?: string;
}

function describe(user: User): string {
  const contact = user.email ?? 'no email';
  return `${user.name} (${user.age}), ${contact}`;
}

console.log(describe({ name: 'Lan', age: 20 }));
console.log(describe({ name: 'Minh', age: 25, email: 'minh@example.com' }));
```

```
Lan (20), no email
Minh (25), minh@example.com
```

## Tự làm (You Do)

Viết từng hàm trong một file `.ts`, chạy bằng `node`, rồi kiểm tra bằng `bash check.sh`.

1. `countOpen(tasks)`: đếm việc chưa xong. Tự viết `interface Task`.
2. `average(numbers)`: mảng rỗng thì trả gì? Ghi điều đó vào kiểu trả về.
3. `repeat(text, times)`: `times` mặc định là 2.

Lời giải (`you_do.ts`):

```typescript
interface Task {
  title: string;
  done: boolean;
}

function countOpen(tasks: Task[]): number {
  return tasks.filter((task) => !task.done).length;
}

function average(numbers: number[]): number | undefined {
  if (numbers.length === 0) return undefined;
  return numbers.reduce((sum, n) => sum + n, 0) / numbers.length;
}

function repeat(text: string, times: number = 2): string {
  return Array.from({ length: times }, () => text).join(' ');
}

console.log(countOpen([{ title: 'a', done: true }, { title: 'b', done: false }]));
console.log(average([2, 4]), average([]));
console.log(repeat('hi'), '|', repeat('hi', 3));
```

Ở bài 2, `number | undefined` buộc người gọi xử lý trường hợp rỗng. Trả `0` thì che mất nó.

# Lỗi hay gặp

## 1. Tưởng Node.js kiểm tra kiểu

`samples/runs_anyway.ts` có hai chỗ sai kiểu:

```typescript
function double(value: number): number {
  return value * 2;
}

console.log(double('21'));
const wrong: number = 'not a number';
console.log(typeof wrong);
```

`misconception_node_checks.sh` chạy nó bằng `node`:

```
42
string
```

Vì sao: Node.js xóa `: number` rồi chạy như JavaScript. `'21' * 2` ra 42 nhờ ép kiểu, nên trông như đúng.

Sửa: chạy `tsc --noEmit` trong CI và trước khi commit.

## 2. Dùng cú pháp không xóa được

`samples/with_enum.ts` khai báo `enum`, chạy qua `broken_enum.sh`:

```
SyntaxError [ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX]: TypeScript enum is not supported in strip-only mode
```

Vì sao: `enum` phải được **biến thành** object JavaScript, không chỉ xóa đi.

Sửa: dùng union của chuỗi, như `type Status = 'open' | 'closed'` ở bài 040. `erasableSyntaxOnly` giúp `tsc` báo sớm lỗi này.

## 3. Dùng `any` cho qua chuyện

`any` tắt kiểm tra ở mọi nơi giá trị đó đi tới. Lỗi gõ nhầm quay lại như JavaScript thường.

Sửa: chưa biết kiểu thì dùng `unknown`. TypeScript sẽ bắt bạn kiểm tra trước khi dùng.

# Tóm tắt

- TypeScript là JavaScript cộng chú thích kiểu.
- `node` xóa kiểu rồi chạy; `tsc --noEmit` mới kiểm tra.
- Ghi kiểu cho tham số và kết quả hàm, để phần còn lại được suy luận.
- `?` là thuộc tính có thể vắng; `interface` đặt tên cho hình dạng object.
- Tránh `any` và các cú pháp như `enum`.

Bài tiếp theo: `040-typescript-everyday-types`, mô tả giá trị có thể thuộc nhiều dạng.
