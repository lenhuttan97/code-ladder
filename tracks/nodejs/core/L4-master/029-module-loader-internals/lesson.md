---
title: ""Bộ nạp module: từ chuỗi 'tea' tới một object""
track: nodejs/core
level: L4
prereqs:
  - tracks/nodejs/core/L1-junior/003-commonjs-vs-esm
  - tracks/nodejs/core/L3-senior/022-event-loop-libuv
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/modules.html
  - https://nodejs.org/docs/latest/api/esm.html
  - https://nodejs.org/docs/latest/api/packages.html  # exports, self-referencing, dual package
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Kể ba bước của việc nạp module: phân giải, nạp, chạy.
2. Viết một `require` thu nhỏ và giải thích cache.
3. Dự đoán kết quả của vòng phụ thuộc ở CommonJS và ở ESM.
4. Đọc trường `exports` và lý giải lỗi `ERR_PACKAGE_PATH_NOT_EXPORTED`.

# Giải thích

Bài 003 dạy cách dùng `import` và `require`. Bài này trả lời: giữa dòng `require('tea')` và object bạn nhận được có chuyện gì?

## Ba bước

1. **Phân giải**: biến chuỗi thành một file cụ thể. `./tea` tìm theo đường dẫn. `tea` tìm trong `node_modules` của thư mục hiện tại rồi các thư mục cha.
2. **Nạp**: đọc file, bọc hoặc biên dịch.
3. **Chạy** đúng một lần, rồi cất kết quả vào **cache**. Khóa của cache là đường dẫn file đầy đủ.

## CommonJS và ESM khác nhau ở thời điểm

**CommonJS** chạy ngay khi gặp `require`, và trả về object `exports` ở trạng thái lúc đó.

**ESM** đọc mọi `import` trước, dựng cả đồ thị, nối các tên với nhau, rồi mới chạy. Tên được import là **liên kết sống** tới biến gốc, không phải bản sao.

# Ví dụ

## Ví dụ mẫu (I Do): `require` trong khoảng 30 dòng

```javascript
// module: how a CommonJS loader works, in about 30 lines.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const cache = new Map();

function resolve(request, fromFolder) {
  const base = path.resolve(fromFolder, request);
  for (const candidate of [base, `${base}.cjs`, `${base}.json`, path.join(base, 'index.cjs')]) {
    if (fs.statSync(candidate, { throwIfNoEntry: false })?.isFile()) return candidate;
  }
  throw new Error(`Cannot find module '${request}'`);
}

function load(request, fromFolder) {
  const filename = resolve(request, fromFolder);
  if (cache.has(filename)) return cache.get(filename).exports;

  const module = { exports: {} };
  cache.set(filename, module);
  const source = fs.readFileSync(filename, 'utf8');
  if (filename.endsWith('.json')) {
    module.exports = JSON.parse(source);
  } else {
    const folder = path.dirname(filename);
    const wrapper = vm.runInThisContext(
      `(function (exports, require, module, __filename, __dirname) {${source}\n})`, { filename });
    wrapper(module.exports, (next) => load(next, folder), module, filename, folder);
  }
  return module.exports;
}

module.exports = { load };
```

Những chỗ đáng nhìn:

1. Mã của module nằm trong thân một hàm. Vì vậy biến ở đầu file không rò ra ngoài, và `require`, `module`, `__dirname` có sẵn mà không ai khai báo: chúng là tham số.
2. `cache.set` đứng **trước** khi chạy. Đây là chi tiết quyết định cách xử lý vòng phụ thuộc.
3. Hàm trả về `module.exports`, đọc sau khi chạy xong. Vì thế gán `module.exports = ...` có tác dụng, còn `exports = ...` chỉ đổi biến cục bộ.

`demo.cjs`:

```javascript
const { load } = require('./mini_require.cjs');

const first = load('./lib/counter', __dirname);
const second = load('./lib/counter.cjs', __dirname);
console.log('same object:', first === second, first.next(), second.next());
console.log('b saw a ready:', load('./lib/a', __dirname).whatBSaw);
console.log('real require agrees:', require('./lib/a.cjs').whatBSaw);
```

```
counter.cjs runs
same object: true 1 2
b saw a ready: false
real require agrees: false
```

`counter.cjs runs` chỉ in một lần, dù nạp bằng hai cách viết: cả hai phân giải ra cùng một đường dẫn. Bộ đếm vì vậy dùng chung.

`lib/a.cjs` và `lib/b.cjs` cần nhau. Khi `b` hỏi `a`, `a` đang chạy dở, nên `b` nhận object chưa đầy đủ: `ready` vẫn là `false`. `require` thật cho cùng kết quả.

## Trường `exports` quyết định cửa vào

Để khỏi cần `node_modules`, ví dụ dùng tính năng tự tham chiếu: package gọi chính nó bằng tên. `package.json`:

```json
{
  "name": "tea",
  "version": "1.0.0",
  "private": true,
  "exports": {
    ".": { "import": "./tea/index.mjs", "require": "./tea/index.cjs" },
    "./menu": "./tea/menu.mjs"
  }
}
```

`resolve.mjs`:

```javascript
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
console.log('import: ', import.meta.resolve('tea'));
console.log('require:', require.resolve('tea'));
console.log('subpath:', import.meta.resolve('tea/menu'));
for (const request of ['tea/secret.mjs', './lib/counter']) {
  try {
    await import(request);
  } catch (error) {
    console.log(request, '->', error.code);
  }
}
```

```
import:  tea/index.mjs
require: tea/index.cjs
subpath: tea/menu.mjs
tea/secret.mjs -> ERR_PACKAGE_PATH_NOT_EXPORTED
./lib/counter -> ERR_MODULE_NOT_FOUND
```

1. Cùng tên `tea`, `import` và `require` ra hai file khác nhau.
2. `tea/menu` có trong danh sách nên dùng được. `tea/secret.mjs` có trên đĩa nhưng không được khai báo, nên bị chặn. Tác giả package nhờ đó đổi được file nội bộ mà không làm hỏng ai.
3. ESM không tự đoán đuôi file: `./lib/counter` thất bại, còn `require` thì tìm ra `.js`.

## Liên kết sống

`live_binding.mjs`:

```javascript
import { createRequire } from 'node:module';
import { count, increase } from './lib/live.mjs';

increase();
console.log('ESM sees the change:', count);

const { total, add } = createRequire(import.meta.url)('./lib/copied.cjs');
add();
console.log('destructured CJS value:', total);
```

```
ESM sees the change: 1
destructured CJS value: 0
```

ESM nhìn thẳng vào biến gốc nên thấy 1. Ở CommonJS, tách `total` ra là chép giá trị tại lúc đó.

## Cùng làm (We Do): hai bản của một package

`two_copies.mjs`:

```javascript
import { createRequire } from 'node:module';
import * as imported from 'tea';

const required = createRequire(import.meta.url)('tea');
console.log(imported.kind, required.kind, 'same module:', imported.kind === required.kind);
```

```
esm cjs same module: false
```

Giả sử `tea` giữ một `Map` kết nối ở mức module. Trả lời:

```
Có mấy Map trong tiến trình?                 ____
Code ESM thêm kết nối, code CJS có thấy không? ____
instanceof giữa hai bản cho kết quả gì?      ____
Cách sửa phía tác giả package:               ____
```

Đáp án: hai; không; `false`; để một bản chứa code thật, bản kia chỉ nạp lại bản đó. Từ Node.js 22.12, `require()` nạp được ESM không có top-level `await`, nên nhiều package mới chỉ phát hành ESM.

## Tự làm (You Do)

1. Thêm vào `mini_require.cjs` việc tìm trong `node_modules` khi tên không bắt đầu bằng `.` hoặc `/`. Viết test với thư mục tạm.
2. Chạy `NODE_DEBUG=module node demo.cjs 2>&1 | head -20` và tìm dòng cho thấy Node.js đang thử các đường dẫn.
3. Xóa mục cache bằng `delete require.cache[...]` rồi `require` lại. Object cũ còn sống không? Ai giữ nó?

Gợi ý bài 3: còn, nếu module khác vẫn giữ tham chiếu. "Nạp lại nóng" bằng cách xóa cache vì vậy hay để lại hai bản cùng tồn tại và rò bộ nhớ.

# Lỗi hay gặp

## 1. Vòng phụ thuộc trong ESM

`broken_cycle.mjs`:

```javascript
import './lib/cycle_a.mjs';
```

`cycle_a` cần `name` từ `cycle_b`, `cycle_b` in `greeting` của `cycle_a`:

```
lib/cycle_b.mjs:3
console.log(greeting);
            ^

ReferenceError: Cannot access 'greeting' before initialization
```

Vì sao: `cycle_b` chạy trước, lúc `greeting` đã có tên nhưng chưa có giá trị. CommonJS trong cùng tình huống cho `undefined` và hỏng muộn hơn. Sửa: chuyển phần chung sang module thứ ba.

## 2. "Cache theo tên package"

Cache theo **đường dẫn**. Nếu `node_modules` có hai phiên bản của cùng một thư viện, bạn có hai bản, hai trạng thái, và `instanceof` thất bại. Sửa: `npm ls <tên>` để tìm bản trùng, `npm dedupe` để gộp.

## 3. Gán `exports = { ... }`

Người gọi nhận object rỗng. Nhìn lại `mini_require.cjs`: `exports` là tham số, gán lại không đụng tới `module.exports`. Sửa: `module.exports = { ... }`.

## 4. Làm việc nặng ở mức module

Kết nối cơ sở dữ liệu ngay khi import khiến test nào import file đó cũng mở kết nối. Sửa: export một hàm khởi tạo, gọi ở điểm vào.

# Tóm tắt

- Phân giải ra đường dẫn, nạp, chạy một lần, cất cache theo đường dẫn.
- CommonJS bọc code trong hàm và chạy khi gặp `require`.
- ESM nối đồ thị trước khi chạy, tên import là liên kết sống.
- `exports` là danh sách cửa vào được phép.
- Vòng phụ thuộc: CJS cho object dở dang, ESM báo lỗi.

Bài tiếp theo: `030-native-addons-napi`, khi module không phải là JavaScript.
