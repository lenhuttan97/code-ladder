---
title: ""Native addon và Node-API: khi nào cần viết C""
track: nodejs/core
level: L4
prereqs:
  - tracks/nodejs/core/L4-master/029-module-loader-internals
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/n-api.html
  - https://nodejs.org/docs/latest/api/addons.html
  - https://nodejs.org/docs/latest/api/worker_threads.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nêu những lý do đúng để cần một native addon.
2. Đọc một addon C nhỏ: nhận tham số, kiểm tra, trả kết quả.
3. Biên dịch và gọi nó từ JavaScript.
4. Dùng số đo để bác bỏ hoặc xác nhận "viết C cho nhanh".

# Giải thích

Bài 029 nạp file JavaScript và JSON. `require` còn nạp được loại thứ ba: file `.node`, một thư viện mã máy. Những gói như `better-sqlite3` hay `sharp` dựa vào nó.

## Lý do để có addon

1. **Dùng thư viện có sẵn** viết bằng C, C++ hoặc Rust: SQLite, xử lý ảnh, driver thiết bị. Đây là lý do phổ biến nhất.
2. **Gọi thứ JavaScript không với tới** của hệ điều hành.
3. **Tính toán rất nặng**, sau khi đã đo và đã thử worker thread hoặc WebAssembly.

## Node-API

**Node-API** (tên cũ N-API) là bộ hàm C ổn định để nói chuyện với Node.js. Addon biên dịch một lần chạy được trên các phiên bản Node.js sau, vì nó không đụng tới bên trong V8.

Mọi giá trị JavaScript trong C là một `napi_value`, một thẻ mờ. Muốn lấy số phải gọi `napi_get_value_uint32`. Muốn trả số phải gọi `napi_create_uint32`. Mỗi lần đổi qua lại đều tốn một chút.

# Ví dụ

## Ví dụ mẫu (I Do): đếm số nguyên tố bằng C

`addon.c`:

```c
#include <node_api.h>
#include <stdint.h>

static napi_value Throw(napi_env env, const char *message) {
  napi_throw_type_error(env, "ERR_INVALID_ARG", message);
  return NULL;
}

// countPrimes(limit): how many primes are below limit?
static napi_value CountPrimes(napi_env env, napi_callback_info info) {
  size_t argc = 1;
  napi_value args[1];
  if (napi_get_cb_info(env, info, &argc, args, NULL, NULL) != napi_ok || argc < 1)
    return Throw(env, "limit is required");

  napi_valuetype type;
  napi_typeof(env, args[0], &type);
  if (type != napi_number) return Throw(env, "limit must be a number");

  uint32_t limit;
  napi_get_value_uint32(env, args[0], &limit);

  uint32_t count = 0;
  for (uint32_t n = 2; n < limit; n++) {
    int prime = 1;
    for (uint32_t d = 2; (uint64_t)d * d <= n; d++) {
      if (n % d == 0) { prime = 0; break; }
    }
    count += prime;
  }

  napi_value result;
  napi_create_uint32(env, count, &result);
  return result;
}

NAPI_MODULE_INIT() {
  napi_value function;
  napi_create_function(env, "countPrimes", NAPI_AUTO_LENGTH, CountPrimes, NULL, &function);
  napi_set_named_property(env, exports, "countPrimes", function);
  return exports;
}
```

Đọc từ dưới lên:

1. `NAPI_MODULE_INIT` chạy khi `require`. Nó tạo hàm và gắn vào `exports`, giống `exports.countPrimes = ...`.
2. `CountPrimes` lấy tham số bằng `napi_get_cb_info`.
3. Kiểm tra kiểu **trước** khi dùng. JavaScript gọi được với bất cứ thứ gì, và C không tự bảo vệ bạn.
4. Báo lỗi bằng `napi_throw_type_error` rồi `return NULL` ngay. Ném xong mà chạy tiếp là lỗi hay gặp.
5. Phần giữa là C thuần, không đụng tới JavaScript.

Biên dịch (`build.sh`) và gọi:

```bash
gcc -O2 -shared -fPIC -I"$headers" addon.c -o build/addon.node
```

`demo.mjs`:

```javascript
import { createRequire } from 'node:module';
import { countPrimes } from './primes.mjs';

const addon = createRequire(import.meta.url)('./build/addon.node');

console.log('C:         ', addon.countPrimes(1000));
console.log('JavaScript:', countPrimes(1000));
try {
  addon.countPrimes('1000');
} catch (error) {
  console.log(error.name, error.code, error.message);
}
```

```
C:          168
JavaScript: 168
TypeError ERR_INVALID_ARG limit must be a number
```

Dự án thật dùng `node-gyp` để biên dịch cho nhiều hệ điều hành. Ở đây gọi thẳng `gcc` để thấy không có phép màu nào.

## Có nhanh hơn không?

`primes.mjs`:

```javascript
// module: the same algorithm in JavaScript.
export function countPrimes(limit) {
  let count = 0;
  for (let n = 2; n < limit; n++) {
    let prime = 1;
    for (let d = 2; d * d <= n; d++) {
      if (n % d === 0) {
        prime = 0;
        break;
      }
    }
    count += prime;
  }
  return count;
}
```

`measure.mjs` chạy cùng thuật toán bằng JavaScript và C (Node.js 22, một máy):

```
one big call, JavaScript:   274.0 ms
one big call, C:            271.2 ms
million tiny calls, JavaScript: 2.7 ms
million tiny calls, C:          20.4 ms
```

1. **Một lần gọi lớn**: bằng nhau. V8 đã biên dịch vòng lặp thành mã máy (`nodejs/javascript` bài 048), và phần lớn thời gian là lệnh chia của CPU.
2. **Một triệu lần gọi nhỏ**: C chậm hơn khoảng 7 lần, vì mỗi lần phải qua biên giới.

C thắng khi dùng được thứ JavaScript không có: lệnh SIMD, bố trí bộ nhớ riêng, hoặc một thư viện đã tối ưu nhiều năm. Viết lại nguyên vòng lặp bằng C thì thường không được gì.

## Cùng làm (We Do): chọn cách làm

Điền A (JavaScript), B (worker thread), C (WebAssembly), D (native addon):

```
Đọc file SQLite từ Node.js, cần gọi thư viện hệ thống:        ____
Băm 10 000 mật khẩu, làm đứng event loop:                      ____
Thuật toán nén viết bằng Rust, cần chạy cả trên trình duyệt:   ____
Phân tích JSON 2 KB mỗi yêu cầu:                               ____
```

Đáp án: D (hoặc `node:sqlite` có sẵn, vốn làm việc này cho bạn); B, vì vấn đề là chặn event loop chứ không phải ngôn ngữ, và `crypto.scrypt` bất đồng bộ đã chạy ở thread pool; C; A.

## Tự làm (You Do)

1. Thêm hàm `sum(a, b)` cho hai số thực (`napi_get_value_double`, `napi_create_double`), có kiểm tra tham số và test.
2. Gọi `countPrimes(-1)`. Dự đoán trước khi chạy, rồi giải thích. Hãy đặt giới hạn trên cho `limit`.
3. Tìm trong `node_modules` của một dự án các file `.node`: `find node_modules -name '*.node'`. Gói nào mang chúng vào, và để làm gì?

Gợi ý bài 2: `napi_get_value_uint32` đổi −1 thành 4 294 967 295, và vòng lặp chạy rất lâu, chặn event loop. Kiểm tra kiểu là chưa đủ; phải kiểm tra cả khoảng giá trị.

# Lỗi hay gặp

## 1. Bỏ qua giá trị trả về của các hàm `napi_*`

Mỗi hàm trả về `napi_status`. Bỏ qua thì biến C có thể chứa rác, và chương trình chết ở một chỗ khác hẳn. JavaScript ném lỗi có stack trace; C thường làm **cả tiến trình** sập. Sửa: kiểm tra từng lời gọi có thể thất bại.

## 2. Tính lâu ngay trong hàm C

Hàm C chạy trên thread chính, nên chặn event loop y như vòng lặp JavaScript. Sửa: dùng `napi_create_async_work`, hoặc gọi addon từ worker thread.

## 3. "Cài gói bị lỗi node-gyp thì xóa `node_modules` tới khi được"

Gói có addon cần bản biên dịch sẵn cho đúng hệ điều hành và kiến trúc, hoặc cần trình biên dịch và Python. Sửa: đọc dòng lỗi đầu tiên; kiểm tra gói có bản sẵn cho phiên bản Node.js và nền tảng của bạn không. Hay gặp khi image Docker dùng Alpine (musl) trong khi gói chỉ có bản glibc.

## 4. Chép `node_modules` từ máy Mac vào container Linux

File `.node` là mã máy của một nền tảng. Sửa: chạy `npm ci` bên trong container và đưa `node_modules` vào `.dockerignore`.

# Tóm tắt

- Addon là thư viện mã máy mà `require` nạp được.
- Lý do chính là dùng lại thư viện có sẵn, không phải tốc độ của vòng lặp.
- Node-API ổn định giữa các phiên bản Node.js.
- Qua biên giới có giá: gọi ít lần, mỗi lần nhiều việc.
- Lỗi trong C làm sập cả tiến trình, nên kiểm tra mọi đầu vào.

Bài tiếp theo: `031-scaling-patterns`, khi một tiến trình không còn đủ.
