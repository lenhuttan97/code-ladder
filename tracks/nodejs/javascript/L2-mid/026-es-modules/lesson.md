---
title: "Module ES: chia chương trình thành nhiều file"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/024-classes
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules
  - https://nodejs.org/docs/latest-v22.x/api/esm.html
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tách hàm và class ra file riêng bằng `export`, dùng lại bằng `import`.
2. Chọn giữa named export và default export.
3. Bật module ES trong Node.js bằng đuôi `.mjs` hoặc `"type": "module"`.
4. Đọc và sửa năm lỗi `import` hay gặp nhất.

# Giải thích

Dự án ở bài 025 đã phải chia hai file bằng `module.exports` và `require`. Đó là **CommonJS**, hệ thống cũ riêng của Node.js. **ES module** là hệ thống chính thức của JavaScript, chạy cả trong trình duyệt lẫn Node.js.

Mỗi module là một file có scope riêng: biến trong file này không lọt sang file khác. Muốn cho nơi khác dùng thì phải `export`; muốn dùng thì phải `import`. Nhìn vài dòng đầu file là biết nó phụ thuộc vào gì.

## Hai kiểu export

| | Named | Default |
|---|---|---|
| Xuất | `export function addTax() {}` | `export default class Cart {}` |
| Nhập | `import { addTax } from './price.mjs'` | `import Cart from './Cart.mjs'` |
| Số lượng mỗi file | tùy ý | tối đa một |
| Tên khi nhập | phải đúng, hoặc đổi bằng `as` | tự đặt |

Nên mặc định dùng **named export**: gõ sai tên thì có lỗi ngay, và trình soạn thảo đổi tên được ở mọi nơi.

## Bật module trong Node.js

- Đặt đuôi file là `.mjs`; hoặc
- Thêm `"type": "module"` vào `package.json`, rồi dùng đuôi `.js` như thường.

Track này dùng `.mjs` để mỗi ví dụ chạy được mà không cần `package.json`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Ba file

`price.mjs` xuất một hằng số và một hàm:

```javascript
export const TAX_RATE = 0.1;

export function addTax(price) {
  return Math.round(price * (1 + TAX_RATE));
}
```

`Cart.mjs` dùng `price.mjs` và xuất mặc định một class:

```javascript
import { addTax } from './price.mjs';

export default class Cart {
  #prices = [];

  add(price) {
    this.#prices.push(price);
  }

  get total() {
    return addTax(this.#prices.reduce((sum, price) => sum + price, 0));
  }
}
```

`demo.mjs` dùng cả hai:

```javascript
import Cart from './Cart.mjs';
import { TAX_RATE, addTax as withTax } from './price.mjs';
import * as price from './price.mjs';

const cart = new Cart();
cart.add(20000);
cart.add(30000);

console.log(cart.total, withTax(1000), TAX_RATE);
console.log(Object.keys(price));
```

```
55000 1100 0.1
[ 'TAX_RATE', 'addTax' ]
```

- Đường dẫn tới file của mình bắt đầu bằng `./` và **có đuôi file**.
- `as` đổi tên khi hai module có tên trùng nhau.
- `import * as price` gom mọi thứ được xuất vào một object.

### Chạy một lần, và chỉ đọc

`counter.mjs`:

```javascript
console.log('counter.mjs runs');

export let count = 0;

export function increase() {
  count += 1;
}
```

`live_binding.mjs`:

```javascript
import { count, increase } from './counter.mjs';
import * as again from './counter.mjs';

increase();
increase();
console.log(count, again.count);

try {
  count = 100;
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
```

```
counter.mjs runs
2 2
TypeError: Assignment to constant variable.
```

- `counter.mjs` được nhập hai lần nhưng chỉ **chạy một lần**. Mọi nơi dùng chung một module.
- `count` phía nhập luôn là giá trị hiện tại, nhưng không gán được từ bên ngoài. Chỉ module sở hữu nó mới sửa được.

### Nhập khi cần

`import` ở đầu file luôn chạy. Khi chỉ cần trong một trường hợp, dùng `import()`, một hàm trả về Promise (bài 029). Trong module, `await` dùng được ngay ở ngoài cùng:

```javascript
const wantsPrices = true;

if (wantsPrices) {
  const { addTax } = await import('./price.mjs');
  console.log(addTax(500));
}
```

Kết quả của `dynamic.mjs`:

```
550
```

## Cùng làm (We Do): module xử lý chữ

Tạo `text.mjs` có hai hàm, rồi dùng chúng:

```js
// text.mjs
____ const capitalize = (text) => text.charAt(0).toUpperCase() + text.slice(1);
____ const initials = (name) => name.split(' ').map((word) => word[0]).join('');

// we_do.mjs
import ____ from '____';
console.log(capitalize('xin chào'), initials('Lê Minh An'));
```

Gợi ý: hai hàm ngang hàng nhau, không hàm nào là "chính". Vậy dùng kiểu export nào?

Đáp án (`text.mjs` và `we_do.mjs`):

```javascript
export const capitalize = (text) => text.charAt(0).toUpperCase() + text.slice(1);
export const initials = (name) => name.split(' ').map((word) => word[0]).join('');
```

```javascript
import { capitalize, initials } from './text.mjs';

console.log(capitalize('xin chào'), initials('Lê Minh An'));
```

```
Xin chào LMA
```

## Tự làm (You Do)

1. Viết `shapes.mjs` **gom lại**: xuất `addTax` từ `price.mjs`, và `capitalize` từ `text.mjs` dưới tên `upperFirst`, mà không cần `import` rồi `export` riêng.
2. Chuyển `accounts.js` của bài 025 sang module ES. Những dòng nào phải sửa?
3. Đổi `export default class Cart` thành named export. Những file nào phải sửa theo?

Lời giải bài 1 (`shapes.mjs`, dùng thử trong `you_do.mjs`):

```javascript
export { addTax } from './price.mjs';
export { capitalize as upperFirst } from './text.mjs';
```

```javascript
import { addTax, upperFirst } from './shapes.mjs';

console.log(addTax(100), upperFirst('trà'));
```

```
110 Trà
```

Bài 2: bỏ `module.exports`, thêm `export` trước mỗi class và hàm; ở nơi dùng, đổi `require` thành `import { ... } from './accounts.mjs'`. Bài 3: `Cart.mjs` và mọi file nhập nó, đổi thành `import { Cart }`.

# Lỗi hay gặp

`misconceptions.mjs` tạo các file sai trong thư mục tạm rồi in lỗi thật:

```
braces around a default export
  SyntaxError: The requested module './cart.mjs' does not provide an export named 'Cart'
no extension
  Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/cart' imported from /main.mjs
no ./
  Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'cart.mjs' imported from /main.mjs
require in a module
  ReferenceError: require is not defined in ES module scope, you can use import instead
import inside if
  SyntaxError: Unexpected string
```

1. **Ngoặc nhọn quanh default export.** Bỏ ngoặc: `import Cart from ...`.
2. **Thiếu đuôi file.** Node.js không tự đoán `.mjs` hay `.js`.
3. **Thiếu `./`.** Không có `./` thì Node.js hiểu là tên một **package** đã cài.
4. **Dùng `require` trong module ES.** Đổi sang `import`.
5. **Đặt `import` trong `if` hoặc trong hàm.** Chỉ được đặt ở ngoài cùng; cần có điều kiện thì dùng `import()`.

Một lỗi khác khó thấy hơn: **nhập vòng**, A nhập B và B nhập A. Một trong hai sẽ thấy biến chưa có giá trị và báo `Cannot access ... before initialization`. Chuyển phần dùng chung sang file thứ ba.

# Tóm tắt

- `export` để chia sẻ, `import` để dùng; mỗi file có scope riêng.
- Mặc định chọn named export.
- Đường dẫn cần `./` và đuôi file.
- Module chạy một lần, và giá trị nhập vào chỉ đọc.

Bài tiếp theo: `027-error-handling`, xử lý khi có chuyện không như ý.
