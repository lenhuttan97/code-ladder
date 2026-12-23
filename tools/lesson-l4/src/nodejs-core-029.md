title: "Bộ nạp module: từ chuỗi 'tea' tới một object"
+ https://nodejs.org/docs/latest/api/esm.html
+ https://nodejs.org/docs/latest/api/packages.html  # exports, self-referencing, dual package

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

@@code mini_require.cjs

Những chỗ đáng nhìn:

1. Mã của module nằm trong thân một hàm. Vì vậy biến ở đầu file không rò ra ngoài, và `require`, `module`, `__dirname` có sẵn mà không ai khai báo: chúng là tham số.
2. `cache.set` đứng **trước** khi chạy. Đây là chi tiết quyết định cách xử lý vòng phụ thuộc.
3. Hàm trả về `module.exports`, đọc sau khi chạy xong. Vì thế gán `module.exports = ...` có tác dụng, còn `exports = ...` chỉ đổi biến cục bộ.

@@code demo.cjs

@@out demo.cjs

`counter.cjs runs` chỉ in một lần, dù nạp bằng hai cách viết: cả hai phân giải ra cùng một đường dẫn. Bộ đếm vì vậy dùng chung.

`lib/a.cjs` và `lib/b.cjs` cần nhau. Khi `b` hỏi `a`, `a` đang chạy dở, nên `b` nhận object chưa đầy đủ: `ready` vẫn là `false`. `require` thật cho cùng kết quả.

## Trường `exports` quyết định cửa vào

Để khỏi cần `node_modules`, ví dụ dùng tính năng tự tham chiếu: package gọi chính nó bằng tên. `package.json`:

@@code package.json

@@code resolve.mjs

@@out resolve.mjs

1. Cùng tên `tea`, `import` và `require` ra hai file khác nhau.
2. `tea/menu` có trong danh sách nên dùng được. `tea/secret.mjs` có trên đĩa nhưng không được khai báo, nên bị chặn. Tác giả package nhờ đó đổi được file nội bộ mà không làm hỏng ai.
3. ESM không tự đoán đuôi file: `./lib/counter` thất bại, còn `require` thì tìm ra `.js`.

## Liên kết sống

@@code live_binding.mjs

@@out live_binding.mjs

ESM nhìn thẳng vào biến gốc nên thấy 1. Ở CommonJS, tách `total` ra là chép giá trị tại lúc đó.

## Cùng làm (We Do): hai bản của một package

@@code two_copies.mjs

@@out two_copies.mjs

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

@@code broken_cycle.mjs

`cycle_a` cần `name` từ `cycle_b`, `cycle_b` in `greeting` của `cycle_a`:

@@out broken_cycle.mjs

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
=====QUIZ
# Quiz: Bộ nạp module

Trả lời mà không mở lại bài.

1. Kể ba bước từ `require('./x')` tới lúc có kết quả.
2. `require`, `module`, `__dirname` từ đâu mà có trong file CommonJS?
3. Vì sao cache phải được ghi trước khi chạy module?
4. `a.cjs` và `b.cjs` cần nhau. `b` thấy gì khi `require('./a.cjs')` lúc `a` đang chạy dở?
5. File có trên đĩa nhưng `import 'pkg/internal.js'` báo `ERR_PACKAGE_PATH_NOT_EXPORTED`. Vì sao?
6. `exports = { run }` không có tác dụng. Giải thích và sửa.
7. `const { total } = require('./x')` rồi `x` tăng `total`. Biến của bạn có đổi không? Với `import { total }` thì sao?
8. `error instanceof ShopError` cho `false` dù rõ ràng là `ShopError`. Nêu một nguyên nhân liên quan tới module.

<details><summary>Đáp án gợi ý</summary>

1. Phân giải thành đường dẫn; nạp (đọc và bọc); chạy một lần rồi cất vào cache.
2. Là tham số của hàm bọc quanh mã nguồn.
3. Để vòng phụ thuộc không lặp vô hạn: lần `require` thứ hai lấy được object đang dở.
4. Object `exports` chưa đầy đủ, chỉ gồm phần đã gán tới lúc đó.
5. Package có trường `exports` và không liệt kê đường dẫn đó.
6. `exports` là biến cục bộ trỏ tới `module.exports`; gán lại chỉ đổi biến. Dùng `module.exports = { run }`.
7. Không, vì đã chép giá trị. Với ESM thì có, vì là liên kết sống.
8. Có hai bản của thư viện: hai phiên bản trong `node_modules`, hoặc một bản ESM và một bản CJS.

</details>
