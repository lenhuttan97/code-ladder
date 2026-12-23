title: Module ES: chia chương trình thành nhiều file
+ https://nodejs.org/docs/latest-v22.x/api/esm.html
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import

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

@@code price.mjs

`Cart.mjs` dùng `price.mjs` và xuất mặc định một class:

@@code Cart.mjs

`demo.mjs` dùng cả hai:

@@code demo.mjs

@@out demo.mjs

- Đường dẫn tới file của mình bắt đầu bằng `./` và **có đuôi file**.
- `as` đổi tên khi hai module có tên trùng nhau.
- `import * as price` gom mọi thứ được xuất vào một object.

### Chạy một lần, và chỉ đọc

`counter.mjs`:

@@code counter.mjs

`live_binding.mjs`:

@@code live_binding.mjs

@@out live_binding.mjs

- `counter.mjs` được nhập hai lần nhưng chỉ **chạy một lần**. Mọi nơi dùng chung một module.
- `count` phía nhập luôn là giá trị hiện tại, nhưng không gán được từ bên ngoài. Chỉ module sở hữu nó mới sửa được.

### Nhập khi cần

`import` ở đầu file luôn chạy. Khi chỉ cần trong một trường hợp, dùng `import()`, một hàm trả về Promise (bài 029). Trong module, `await` dùng được ngay ở ngoài cùng:

@@code dynamic.mjs

Kết quả của `dynamic.mjs`:

@@out dynamic.mjs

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

@@code text.mjs

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

1. Viết `shapes.mjs` **gom lại**: xuất `addTax` từ `price.mjs`, và `capitalize` từ `text.mjs` dưới tên `upperFirst`, mà không cần `import` rồi `export` riêng.
2. Chuyển `accounts.js` của bài 025 sang module ES. Những dòng nào phải sửa?
3. Đổi `export default class Cart` thành named export. Những file nào phải sửa theo?

Lời giải bài 1 (`shapes.mjs`, dùng thử trong `you_do.mjs`):

@@code shapes.mjs

@@code you_do.mjs

@@out you_do.mjs

Bài 2: bỏ `module.exports`, thêm `export` trước mỗi class và hàm; ở nơi dùng, đổi `require` thành `import { ... } from './accounts.mjs'`. Bài 3: `Cart.mjs` và mọi file nhập nó, đổi thành `import { Cart }`.

# Lỗi hay gặp

`misconceptions.mjs` tạo các file sai trong thư mục tạm rồi in lỗi thật:

@@out misconceptions.mjs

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
=====QUIZ
# Quiz: Module ES

Trả lời mà không mở lại bài.

1. Viết cú pháp nhập: (a) named export `sum`; (b) default export của `./User.mjs`; (c) cả hai từ cùng một file.
2. Nêu hai cách để Node.js coi một file là module ES.
3. File `config.mjs` có `console.log('load')` và được năm file nhập. Dòng đó in mấy lần?
4. Tìm hai lỗi: `import { readTime } from 'utils/time';` với file `utils/time.mjs` của chính dự án.
5. `import { total } from './cart.mjs'; total = 0;` có chạy không? Muốn đặt lại `total` thì làm thế nào?
6. Vì sao named export an toàn hơn default export khi đổi tên hàm?
7. Chỉ khi người dùng bấm "Xuất PDF" mới cần `pdf.mjs`, một file rất nặng. Viết thế nào?
8. A nhập B, B nhập A. Triệu chứng thường gặp là gì? Sửa thế nào?

<details><summary>Đáp án gợi ý</summary>

1. (a) `import { sum } from './math.mjs'`; (b) `import User from './User.mjs'`; (c) `import User, { sum } from './file.mjs'`.
2. Đuôi `.mjs`, hoặc `"type": "module"` trong `package.json`.
3. Một lần.
4. Thiếu `./` ở đầu và thiếu đuôi `.mjs`.
5. Không: giá trị nhập vào chỉ đọc. Module `cart` phải xuất một hàm `reset`.
6. Tên nhập phải khớp, nên quên sửa một chỗ là lỗi ngay. Default thì mỗi nơi đặt một tên.
7. `const { exportPdf } = await import('./pdf.mjs');` bên trong hàm xử lý.
8. `Cannot access ... before initialization`. Tách phần dùng chung ra file thứ ba.

</details>
