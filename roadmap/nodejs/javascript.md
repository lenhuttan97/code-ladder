# Roadmap: nodejs/javascript

- Track: `nodejs/javascript`
- Học trước: none
- Nguồn chính:
  - https://javascript.info/
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript
  - Marijn Haverbeke, *Eloquent JavaScript*, 3rd ed., 2018 (dùng bản 3rd, không dùng bản 2nd vì 2nd dạy ES5): https://eloquentjavascript.net/
  - Kyle Simpson, *You Don't Know JS Yet* (miễn phí, CC BY-NC-ND 4.0): https://github.com/getify/You-Dont-Know-JS
  - https://www.freecodecamp.org/learn/javascript-v9
  - https://www.typescriptlang.org/docs/

Track này dạy ngôn ngữ JavaScript, chạy bằng Node.js nhưng không cần biết
runtime. Phần runtime (npm, `fs`, stream, HTTP...) nằm ở `nodejs/core`;
framework ở `nodejs/express` và `nodejs/nestjs`. Mini-project ghi rõ bằng
chữ "Mini-project".

Giấy phép nguồn: javascript.info (dựa trên CC BY-NC), *Eloquent JavaScript* (CC BY-NC) và *You Don't Know JS Yet* (CC BY-NC-ND 4.0) đều cấm dùng thương mại. Kênh sẽ bật kiếm tiền, nên chỉ đọc ba nguồn này để kiểm chứng; giải thích, ví dụ và hình phải tự làm, không diễn giải theo sách.

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình JavaScript đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `hello-world` — Chào JavaScript | Chạy chương trình đầu tiên bằng `node`, in ra console | — | https://javascript.info/hello-world |
| 002 | `variables` — Biến `let` và `const` | Khai báo biến, biết khi nào dùng `const`, tránh `var` | 001 | https://javascript.info/variables |
| 003 | `data-types` — Kiểu dữ liệu | Phân biệt string, number, boolean, `null`, `undefined`, dùng `typeof` | 002 | https://javascript.info/types |
| 004 | `type-conversion` — Ép kiểu | Hiểu chuyển kiểu ngầm và tường minh, tránh bẫy `"5" + 1` | 003 | https://javascript.info/type-conversions |
| 005 | `operators` — Toán tử | Dùng toán tử số học, gán, tăng giảm trong biểu thức | 003 | https://javascript.info/operators |
| 006 | `comparison-logic` — So sánh và logic | Dùng `===`, `&&`, `\|\|`, `??` và hiểu giá trị truthy/falsy | 004, 005 | https://javascript.info/comparison |
| 007 | `conditionals` — Rẽ nhánh | Dùng `if/else`, `switch` và toán tử ba ngôi | 006 | https://javascript.info/ifelse |
| 008 | `loops` — Vòng lặp | Lặp bằng `for`, `while`, `for...of`, dùng `break`/`continue` | 007 | https://javascript.info/while-for |
| 009 | `functions` — Hàm | Khai báo, gọi hàm, tham số mặc định, giá trị trả về, arrow function | 008 | Eloquent JavaScript 3rd ed. ch. 3; https://javascript.info/function-basics |
| 010 | `project-calculator` — Mini-project: máy tính dòng lệnh | Đọc đối số, tính phép toán, in kết quả từ 3 hàm nhỏ | 001–009 | https://javascript.info/function-basics |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 011 | `arrays` — Mảng | Tạo, truy cập, thêm, xóa phần tử và duyệt mảng | 010 | https://javascript.info/array |
| 012 | `array-methods` — Phương thức mảng | Dùng `slice`, `splice`, `find`, `includes`, `sort`, `join` | 011 | https://javascript.info/array-methods |
| 013 | `higher-order-functions` — Hàm bậc cao | Dùng `map`, `filter`, `reduce`, `forEach` thay vòng lặp | 012 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce |
| 014 | `project-grade-report` — Mini-project: bảng điểm | Tính trung bình, xếp hạng, lọc học sinh từ mảng điểm | 011–013 | https://javascript.info/array-methods |
| 015 | `objects` — Đối tượng | Tạo object, thuộc tính, phương thức, `Object.keys/entries` | 014 | Eloquent JavaScript 3rd ed. ch. 4; https://javascript.info/object |
| 016 | `destructuring-spread` — Destructuring và spread | Tách giá trị bằng destructuring, sao chép và gộp bằng `...` | 015 | https://javascript.info/destructuring-assignment |
| 017 | `strings-numbers` — Chuỗi và số | Dùng string method, template literal, `Number`, `Math` | 015 | https://javascript.info/string |
| 018 | `json` — JSON | Dùng `JSON.parse` và `JSON.stringify`, nhận ra lỗi cú pháp | 015 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON |
| 019 | `project-contact-book` — Mini-project: sổ liên lạc | Thêm, tìm, xóa liên hệ và lưu vào chuỗi JSON | 015–018 | https://javascript.info/json |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 020 | `scope-hoisting` — Phạm vi và hoisting | Phân biệt scope khối, hàm, toàn cục và hiểu hoisting | 019 | https://developer.mozilla.org/en-US/docs/Glossary/Hoisting |
| 021 | `closures` — Closure | Giải thích closure và dùng nó để giữ trạng thái riêng | 020 | Eloquent JavaScript 3rd ed. ch. 3; https://javascript.info/closure |
| 022 | `this-binding` — `this` và `call/apply/bind` | Đoán đúng `this` trong từng cách gọi và gán lại bằng `bind` | 021 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this |
| 023 | `prototypes` — Prototype | Giải thích chuỗi prototype và kế thừa nguyên mẫu | 022 | Eloquent JavaScript 3rd ed. ch. 6; https://javascript.info/prototype-inheritance |
| 024 | `classes` — Class | Viết class, `constructor`, `extends`, `static`, trường private | 023 | Eloquent JavaScript 3rd ed. ch. 6; https://javascript.info/classes |
| 025 | `project-bank-account` — Mini-project: tài khoản ngân hàng | Mô hình hóa tài khoản bằng class, có kế thừa và kiểm tra số dư | 020–024 | https://javascript.info/class-inheritance |
| 026 | `es-modules` — Module ES | Xuất và nhập bằng `import`/`export`, tách chương trình thành file | 024 | Eloquent JavaScript 3rd ed. ch. 10; https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules |
| 027 | `error-handling` — Xử lý lỗi | Dùng `try/catch/finally`, `throw`, tạo class lỗi riêng | 024 | https://javascript.info/error-handling |
| 028 | `callbacks` — Callback | Viết hàm bất đồng bộ bằng callback và nhận ra "callback hell" | 027 | Eloquent JavaScript 3rd ed. ch. 11; https://javascript.info/callbacks |
| 029 | `promises` — Promise | Tạo và nối Promise, bắt lỗi bằng `.catch` | 028 | Eloquent JavaScript 3rd ed. ch. 11; https://javascript.info/promise-basics |
| 030 | `async-await` — `async/await` | Viết lại chuỗi Promise bằng `async/await` và `try/catch` | 029 | Eloquent JavaScript 3rd ed. ch. 11; https://javascript.info/async-await |
| 031 | `event-loop-basics` — Vòng lặp sự kiện (mức ngôn ngữ) | Dự đoán thứ tự `setTimeout`, microtask, macrotask | 030 | Eloquent JavaScript 3rd ed. ch. 11; https://javascript.info/event-loop |
| 032 | `project-async-fetcher` — Mini-project: tải nhiều nguồn | Gọi nhiều tác vụ giả lập, xử lý lỗi và hiển thị kết quả theo thứ tự | 028–031 | https://javascript.info/async |
| 033 | `debugging-and-testing` — Gỡ lỗi và test đầu tiên | Đặt breakpoint, đọc stack trace; viết vài test nhỏ bằng `node:test` (đi sâu ở `nodejs/core#013` và `nodejs/core#015`) | 026, 027 | https://nodejs.org/learn/getting-started/debugging; https://nodejs.org/learn/test-runner/using-test-runner |
| 034 | `map-set` — `Map`, `Set` và `WeakMap` | Chọn `Map`/`Set` thay object/mảng khi cần khóa bất kỳ hoặc giá trị duy nhất | 026 | https://javascript.info/map-set |
| 035 | `iterators-generators` — Iterator và generator | Viết đối tượng duyệt được và generator `function*` | 034 | https://javascript.info/generators |
| 036 | `regex` — Biểu thức chính quy | Viết regex để kiểm tra và trích chuỗi, dùng `match`, `replace` | 017 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions |
| 037 | `date-intl` — `Date`, `Temporal` và `Intl` | Làm việc với ngày giờ, múi giờ và định dạng theo locale; dùng `Temporal` (bật sẵn từ Node.js 26) và đọc được code `Date` cũ | 017 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl; https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal; https://nodejs.org/en/blog/release/v26.0.0 |
| 038 | `project-log-parser` — Mini-project: phân tích log | Đọc log mẫu, dùng regex, `Map`, `Date` để đếm lỗi theo giờ; có test | 033–037 | https://javascript.info/regexp-introduction |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 039 | `typescript-basics` — TypeScript căn bản | Thêm kiểu cho biến, hàm, object; chạy thẳng file `.ts` bằng Node.js, kiểm tra kiểu bằng `tsc --noEmit`; biết Node.js chỉ xóa kiểu, không kiểm tra kiểu | 038 | https://www.typescriptlang.org/docs/handbook/2/basic-types.html; https://nodejs.org/api/typescript.html |
| 040 | `typescript-everyday-types` — Kiểu thường dùng | Dùng union, interface, type alias, narrowing | 039 | https://www.typescriptlang.org/docs/handbook/2/everyday-types.html |
| 041 | `typescript-generics` — Generic | Viết hàm và kiểu generic có ràng buộc | 040 | https://www.typescriptlang.org/docs/handbook/2/generics.html |
| 042 | `project-typed-utils` — Mini-project: thư viện tiện ích có kiểu | Chuyển bộ hàm tiện ích sang TypeScript, bật `strict` | 039–041 | https://www.typescriptlang.org/tsconfig/#strict |
| 043 | `promise-combinators` — Promise.all, allSettled, race | Chạy song song, đặt timeout và hủy bằng `AbortController` | 031 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled |
| 044 | `functional-patterns` — Mẫu hàm | Dùng hàm thuần, bất biến, composition, currying | 021, 013 | https://javascript.info/currying-partials |
| 045 | `memory-references` — Tham chiếu và bộ nhớ | Phân biệt truyền giá trị/tham chiếu, sao chép sâu, hiểu garbage collection | 034 | https://javascript.info/garbage-collection |
| 046 | `proxy-symbols` — Proxy, Symbol, Reflect | Chặn thao tác trên object bằng `Proxy`, dùng `Symbol` làm khóa | 023 | https://javascript.info/proxy |
| 047 | `project-mini-event-lib` — Mini-project: thư viện sự kiện nhỏ | Viết `on/off/emit` có kiểu, test bằng vài ca | 043–046 | https://javascript.info/proxy |

## L4 — Master (tùy chọn)
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 048 | `engine-internals` — Bên trong engine | Giải thích JIT, hidden class và vì sao thứ tự thuộc tính ảnh hưởng tốc độ | 045 | https://v8.dev/blog/fast-properties |
| 049 | `language-evolution` — Chuẩn ECMAScript | Theo dõi đề xuất TC39 và dùng tính năng mới có kiểm soát | 048 | https://github.com/tc39/proposals |
| 050 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích closure hoặc event loop cho người mới | 048–049 | — |

## Đối chiếu từ `roadmap/nodejs.md`

| Cũ | Mới |
|---|---|
| 001 hello-world | `nodejs/javascript#001` |
| 002 variables-data-types | `#002`, `#003`, `#004` |
| 003 operators | `#005`, `#006` |
| 004 conditionals | `#007` |
| 005 functions | `#009` |
| 006 loops | `#008` |
| 007 arrays | `#011`, `#012` |
| 008 objects | `#015`, `#022` (`this`) |
| 009 higher-order-functions | `#013` |
| 010 asynchronous-js | `#028`, `#029`, `#030`, `#031` |
| 013 modules | `#026` (ESM); CommonJS ở `nodejs/core#003` |
| 022 validation (Zod/Joi) | `nodejs/express#007` |

Bài mới: `#010`, `#014`, `#016`–`#021`, `#023`–`#025`, `#027`, `#032`–`#050`.

Cập nhật 2026-12-22 (rà cho người mới): thêm `debugging-and-testing` (`#033`).
