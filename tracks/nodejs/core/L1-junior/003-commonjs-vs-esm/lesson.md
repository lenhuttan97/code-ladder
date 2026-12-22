---
title: "CommonJS và ES module"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/002-npm-package-json
  - tracks/nodejs/javascript/L2-mid/026-es-modules
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/esm.html
  - https://nodejs.org/docs/latest/api/packages.html#determining-module-system  # type, .mjs, .cjs
  - https://nodejs.org/docs/latest/api/modules.html  # require, module.exports
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đọc và viết cả hai kiểu: `require`/`module.exports` và `import`/`export`.
- Chọn kiểu module bằng `"type"` trong `package.json` hoặc đuôi file.
- Import module có sẵn, file của mình, và package.
- Sửa ba lỗi hay gặp khi trộn hai kiểu.

# Giải thích

Chương trình dài thì chia ra nhiều file, mỗi file là một **module**. Node.js có hai hệ thống module, vì khi Node.js ra đời (2009) JavaScript chưa có hệ thống nào.

## 1. Hai kiểu

| | CommonJS (CJS) | ES module (ESM) |
|---|---|---|
| Xuất | `module.exports = { add }` | `export function add() {}` |
| Nhập | `const { add } = require("./math")` | `import { add } from "./math.js"` |
| Đuôi file khi nhập | bỏ được | **bắt buộc** ghi |
| Chuẩn | riêng của Node.js | chuẩn của JavaScript, trình duyệt cũng dùng |
| `__dirname` | có | dùng `import.meta.dirname` |

Dự án mới: dùng ESM. Vẫn cần đọc được CJS, vì rất nhiều code và tài liệu cũ dùng nó.

## 2. Node.js chọn kiểu thế nào

1. Đuôi `.mjs` là ESM, `.cjs` là CJS.
2. Đuôi `.js`: xem `"type"` trong `package.json` gần nhất. `"module"` là ESM, `"commonjs"` là CJS.
3. Không ghi `type`: coi là CJS, và Node.js bản mới thử lại bằng ESM nếu thấy cú pháp `import`. Đừng dựa vào điều này; hãy ghi rõ `"type": "module"`.

## 3. Ba loại đường dẫn

- `"node:fs"`: module có sẵn. Tiền tố `node:` cho biết chắc chắn không phải package.
- `"./math.js"`, `"../lib/x.js"`: file của bạn, bắt đầu bằng `./` hoặc `../`.
- `"dayjs"`: package trong `node_modules`.

## 4. Xuất có tên và mặc định

`export function add` là xuất **có tên**, nhập bằng đúng tên trong ngoặc nhọn. `export default add` là xuất **mặc định**, nhập bằng tên tùy ý, không ngoặc nhọn. Ưu tiên có tên: gõ sai là báo lỗi ngay, và tìm trong dự án dễ hơn.

# Ví dụ

Các file nằm trong `code/`, có `package.json` ghi `"type": "module"`. `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): một module, hai kiểu

Module ESM, file `price.js`:

```js
export const TAX_PERCENT = 8;

export function addTax(price) {
  return price + (price * TAX_PERCENT) / 100;
}
```

Dùng nó, file `app.js`:

```js
import { basename } from "node:path";
import { addTax, TAX_PERCENT } from "./price.js";

console.log(`Thuế ${TAX_PERCENT}%:`, addTax(100000));
console.log("File:", basename(import.meta.filename));
```

```text
Thuế 8%: 108000
File: app.js
```

Cùng việc đó bằng CommonJS, file `app-old.cjs`:

```js
const { basename } = require("node:path");

const TAX_PERCENT = 8;
function addTax(price) {
  return price + (price * TAX_PERCENT) / 100;
}
module.exports = { addTax };

if (require.main === module) {
  console.log(addTax(100000), basename(__filename));
}
```

```text
108000 app-old.cjs
```

Vì sao viết thế này?

- `"./price.js"` có cả `./` lẫn đuôi `.js`. Thiếu một trong hai là lỗi.
- Đuôi `.cjs` cho phép giữ file cũ trong một dự án ESM.
- `require.main === module` đúng khi file được chạy trực tiếp, sai khi được nhập.

## Cùng làm (We Do): nhập CJS từ ESM

Yêu cầu: dự án mới (ESM) cần dùng hàm `addTax` trong `app-old.cjs`, và module `node:fs` để đếm file `.js` trong thư mục.

Điền các chỗ trống. Gợi ý: với file CJS, `module.exports` trở thành phần xuất mặc định.

```js
import ____ from "./app-old.cjs";
import { readdirSync } from "____";

console.log(old.addTax(50000));
const files = readdirSync(import.meta.____).filter((name) => name.startsWith("price"));
console.log(files);
```

Đáp án (`we_do_mix.js`):

```js
import old from "./app-old.cjs";
import { readdirSync } from "node:fs";

console.log(old.addTax(50000));
const files = readdirSync(import.meta.dirname).filter((name) => name.startsWith("price"));
console.log(files);
```

Kết quả:

```text
54000
[ 'price.js' ]
```

ESM nhập CJS luôn được. Chiều ngược lại, `require` một ESM, chỉ được trên Node.js bản mới và khi module đó không dùng `await` ở mức ngoài cùng.

## Tự làm (You Do)

1. **`shapes.js`** và **`you_do_1_shapes.js`** — module xuất `area(w, h)` và `perimeter(w, h)`; chương trình in cả hai cho 3 × 4. Kết quả: `12 14`.
2. **`you_do_2_rename.js`** — nhập `addTax` nhưng đổi tên thành `withTax`. In thuế của 1000. Kết quả: `1080`.
3. **`you_do_3_once.js`** — nhập `price.js` hai lần bằng `await import(...)` và kiểm tra hai kết quả có là một object không. Kết quả: `true`. Điều đó nói gì về số lần module được chạy?

# Lỗi hay gặp

## 1. `require` trong ESM

Sai (`broken_require.js`):

```js
const { readFileSync } = require("node:fs");
```

Lỗi thật:

```text
ReferenceError: require is not defined in ES module scope, you can use import instead
```

Vì sao: `package.json` ghi `"type": "module"`. Thường do chép code từ bài viết cũ. Cách sửa: `import { readFileSync } from "node:fs";`.

## 2. Thiếu đuôi file

Sai (`broken_extension.js`):

```js
import { addTax } from "./price";
console.log(addTax(1));
```

Lỗi thật:

```text
Error [ERR_MODULE_NOT_FOUND]: Cannot find module
```

Vì sao: ESM không tự thêm `.js`. Cách sửa: `"./price.js"`.

## 3. Nhầm có tên với mặc định

Sai (`broken_default.js`):

```js
import addTax from "./price.js";
console.log(addTax(1));
```

Lỗi thật:

```text
SyntaxError: The requested module './price.js' does not provide an export named 'default'
```

Vì sao: `price.js` chỉ xuất có tên. Cách sửa: `import { addTax } from "./price.js";`.

# Tóm tắt

- ESM (`import`/`export`) cho dự án mới; đọc được CJS (`require`/`module.exports`).
- `"type": "module"`, hoặc đuôi `.mjs`/`.cjs`.
- ESM: ghi đủ `./` và đuôi file; `node:` cho module có sẵn.
- `import.meta.dirname` thay cho `__dirname`.

Bài tiếp theo: `004-fs-path` — đọc, ghi file.
