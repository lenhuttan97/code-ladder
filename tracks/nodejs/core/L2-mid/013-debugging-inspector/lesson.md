---
title: "Debug server Node.js bằng inspector"
track: nodejs/core
level: L2
prereqs:
  - tracks/nodejs/core/L1-junior/012-project-static-server
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/getting-started/debugging
  - https://nodejs.org/docs/latest-v22.x/api/debugger.html
  - https://code.visualstudio.com/docs/nodejs/nodejs-debugging
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gắn DevTools hoặc VS Code vào một server Node.js đang chạy.
2. Dừng ở breakpoint, xem biến, và tính thử biểu thức tại chỗ dừng.
3. Đọc stack trace của code bất đồng bộ.
4. Nêu lý do không được mở cổng inspector ra mạng.

# Giải thích

`nodejs/javascript#033` dùng breakpoint cho một script chạy rồi thoát. Server ở bài 012 thì khác: nó chạy mãi, và lỗi chỉ xuất hiện khi có một request cụ thể. Bạn cần **gắn** debugger vào chương trình đang chạy rồi gửi request đó.

`node --inspect server.mjs` mở thêm một cổng riêng, mặc định `127.0.0.1:9229`. Công cụ debug nối vào cổng đó và ra lệnh: đặt breakpoint, chạy tiếp, đọc biến. DevTools của Chrome và VS Code đều nói cùng một ngôn ngữ, tên là Chrome DevTools Protocol.

| Lệnh | Khi nào dùng |
|---|---|
| `node --inspect app.mjs` | server chạy lâu; nối vào lúc nào cũng được |
| `node --inspect-brk app.mjs` | dừng ngay dòng đầu; dùng khi lỗi xảy ra lúc khởi động |
| `node inspect app.mjs` | debug ngay trong terminal, khi không có giao diện |

# Ví dụ

## Ví dụ mẫu (I Do): tổng tiền kỳ lạ

`server.mjs` tính tổng giỏ hàng cộng phí giao:

```javascript
// module: the buggy server, started by the reader or by inspect.mjs
import { createServer } from 'node:http';

const cart = [
  { name: 'trà', price: 30000, quantity: 2 },
  { name: 'bánh', price: 45000, quantity: '1' },
];

export function total(items, shipping) {
  let sum = shipping;
  for (const item of items) {
    sum += item.price * item.quantity;
  }
  return sum;
}

const server = createServer((request, response) => {
  const url = new URL(request.url, 'http://localhost');
  const shipping = url.searchParams.get('shipping') ?? 0;
  const result = total(cart, shipping);
  response.end(JSON.stringify({ total: result }));
});

server.listen(Number(process.env.PORT ?? 3000), () => {
  console.log(`listening on ${server.address().port}`);
});
```

Không có phí thì trả về `105000`, đúng. Với `?shipping=15000`, kết quả lại là một chuỗi rất dài. Không có lỗi, không có stack trace.

### Các bước với Chrome

1. Chạy `node --inspect server.mjs`.
2. Mở `chrome://inspect` trong Chrome, bấm **inspect** dưới tên chương trình.
3. Ở thẻ **Sources**, mở `server.mjs`, bấm vào số dòng `sum += item.price * item.quantity`.
4. Ở terminal khác: `curl 'http://localhost:3000/?shipping=15000'`. Lệnh đứng chờ, vì server đang dừng.
5. Xem khung **Scope**, hoặc gõ biểu thức vào **Console**: nó chạy ngay tại chỗ dừng.

### Các bước với VS Code

Mở **Run and Debug**, chọn **JavaScript Debug Terminal**, rồi chạy `node server.mjs` trong terminal đó. Breakpoint đặt trong trình soạn thảo hoạt động luôn.

### Điều debugger nhìn thấy

`inspect.mjs` làm đúng các bước trên bằng code, qua giao thức của inspector:

```
paused in total at line 12
  sum = 15000
  typeof sum = string
  typeof shipping = string
  item.name = trà
answer: { total: '150006000045000' }
```

`sum` là **chuỗi** `'15000'` ngay từ đầu. `searchParams.get` luôn trả về chuỗi, và chuỗi cộng số là nối chuỗi. Sửa bằng cách đổi sang số ở **chỗ đọc vào**, và kiểm tra luôn:

```javascript
import assert from 'node:assert/strict';
import { test } from 'node:test';

export function total(items, shipping) {
  const fee = Number(shipping);
  if (!Number.isFinite(fee) || fee < 0) {
    throw new RangeError(`bad shipping fee: ${shipping}`);
  }
  return items.reduce((sum, item) => sum + item.price * Number(item.quantity), fee);
}

const cart = [{ price: 30000, quantity: 2 }, { price: 45000, quantity: '1' }];

test('shipping from the query string is a number', () => {
  assert.equal(total(cart, '15000'), 120000);
  assert.equal(total(cart, 0), 105000);
});

test('rejects a fee that is not a number', () => {
  assert.throws(() => total(cart, 'abc'), RangeError);
});
```

Phần `fee` bắt được cả `'abc'`: `Number('abc')` là `NaN`, và `NaN` cộng gì cũng ra `NaN`.

### Stack trace của code bất đồng bộ

```javascript
async function readPrice(product) {
  await null;
  return product.price.amount;
}

async function buildInvoice(products) {
  const prices = [];
  for (const product of products) {
    prices.push(await readPrice(product));
  }
  return prices;
}

try {
  await buildInvoice([{ price: { amount: 5 } }, {}]);
} catch (error) {
  console.log(error.stack.split('\n').map((line) => line.replace(/file:\/\/.*\//, '')).join('\n'));
}
```

Kết quả của `stack.mjs`:

```
TypeError: Cannot read properties of undefined (reading 'amount')
    at readPrice (stack.mjs:3:24)
    at async buildInvoice (stack.mjs:9:17)
    at async stack.mjs:15:3
```

Chữ `async` đứng trước cho biết hàm đó đang `await` ở dòng ấy. Đi từ trên xuống: `readPrice` nổ, `buildInvoice` gọi nó ở dòng 9. Nhờ `await`, Node.js nối lại được chuỗi gọi; quên `await` thì phần dưới biến mất.

## Cùng làm (We Do): breakpoint có điều kiện

Giỏ hàng có 500 món, chỉ một món gây lỗi. Bấm **Continue** 500 lần thì không ổn.

1. Bấm chuột phải vào số dòng, chọn **Add conditional breakpoint**.
2. Nhập điều kiện: `typeof item.quantity ____ 'number'`.
3. Chạy lại. Chương trình dừng ở món nào? ____

Gợi ý: trong `cart` ở trên, món nào có `quantity` là chuỗi?

Đáp án: `!==`; dừng ở `bánh`. Cùng menu đó còn có **logpoint**: in một biểu thức mỗi lần đi qua, không dừng và không phải sửa code.

## Tự làm (You Do)

1. Chạy `server.mjs`, làm lại các bước với Chrome hoặc VS Code, và ghi giá trị `sum` ở **vòng lặp thứ hai**.
2. Dùng **Step Into** để đi từ hàm xử lý request vào `total`. **Step Over** ở cùng dòng đó khác gì?
3. Server lỗi ngay khi khởi động, trước khi bạn kịp nối vào. Dùng cờ nào?

Đáp án: (1) `'1500060000'`, chuỗi `'15000'` nối với `60000`. (2) Step Over chạy hết `total` rồi dừng ở dòng kế tiếp. (3) `--inspect-brk`.

# Lỗi hay gặp

1. **Mở inspector ra ngoài: `--inspect=0.0.0.0`.** Ai nối được vào cổng đó thì chạy được **bất kỳ code nào** trên máy chủ. Giữ `127.0.0.1`, và dùng SSH tunnel khi debug từ xa: `ssh -L 9229:localhost:9229 may-chu`.
2. **Dừng breakpoint trên server đang phục vụ khách.** Chỉ có một luồng: bạn dừng thì mọi request đều đứng. Trên máy chủ thật, dùng log (bài 014).
3. **`Starting inspector on 127.0.0.1:9229 failed: address already in use`.** Còn một tiến trình debug cũ. Tắt nó, hoặc chọn cổng khác: `--inspect=9230`.
4. **Sửa code mà không khởi động lại.** Node.js vẫn chạy bản cũ, nên breakpoint lệch dòng. Kết hợp `node --inspect --watch server.mjs`.

# Tóm tắt

- `--inspect` cho phép gắn debugger vào server đang chạy; `--inspect-brk` dừng ngay từ đầu.
- Đặt breakpoint rồi gửi đúng request gây lỗi.
- Xem cả **kiểu** của biến, không chỉ giá trị.
- Breakpoint có điều kiện và logpoint tiết kiệm nhiều thời gian.
- Không bao giờ mở cổng inspector ra mạng.

Bài tiếp theo: `014-logging-pino`, thứ thay cho debugger khi chương trình chạy trên máy chủ thật.
