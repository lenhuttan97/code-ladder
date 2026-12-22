---
title: "Test với node:test: mock, thời gian giả và server thật"
track: nodejs/core
level: L2
prereqs:
  - tracks/nodejs/core/L1-junior/003-commonjs-vs-esm
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/test.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tổ chức test bằng `describe`, `it` và `beforeEach`.
2. Thay cơ sở dữ liệu và email bằng mock, rồi kiểm tra chúng được gọi đúng.
3. Test code có `setTimeout` mà không phải chờ.
4. Test một HTTP server qua cổng thật, và đọc báo cáo độ phủ.

# Giải thích

`nodejs/javascript#033` test các hàm thuần: đưa vào, lấy ra, so sánh. Code thật còn gọi cơ sở dữ liệu, gửi email, đọc đồng hồ. Test mà gửi email thật thì chậm, không ổn định, và làm phiền khách hàng.

## Đưa phụ thuộc từ ngoài vào

Nếu `orders.mjs` tự `import` module gửi email thì rất khó thay. Nếu nó **nhận** `mailer` làm tham số thì test đưa vào bản giả. Đây là *dependency injection*, và nó giúp ích cả ngoài việc test.

## Mock

**Mock** là hàm giả có ghi chép: được gọi mấy lần, với tham số nào. `mock.fn(cách_cư_xử)` tạo ra nó.

Chỉ mock những gì ở **ranh giới**: mạng, cơ sở dữ liệu, thời gian, ngẫu nhiên. Mock cả các hàm nội bộ thì test chỉ còn chép lại code, và hỏng mỗi khi bạn dọn dẹp.

## Bốn phần của một test tốt

1. **Chuẩn bị** dữ liệu.
2. **Làm** một việc.
3. **Kiểm tra** kết quả nhìn thấy được.
4. Độc lập: chạy một mình hay chạy cùng test khác đều như nhau.

# Ví dụ

## Ví dụ mẫu (I Do)

### Dịch vụ đặt hàng

`orders.mjs` nhận kho, bộ gửi mail và cả đồng hồ:

```javascript
// module: code under test
export class OutOfStockError extends Error {
  name = 'OutOfStockError';
}

/** store: { getStock(id), saveOrder(order) }, mailer: { send(to, text) } */
export function createOrderService({ store, mailer, now = () => new Date() }) {
  return {
    async place({ productId, quantity, email }) {
      if (!Number.isInteger(quantity) || quantity < 1) {
        throw new RangeError('quantity must be a positive whole number');
      }
      const stock = await store.getStock(productId);
      if (stock < quantity) {
        throw new OutOfStockError(`${productId}: ${stock} left`);
      }
      const order = { productId, quantity, createdAt: now().toISOString() };
      await store.saveOrder(order);
      await mailer.send(email, `Đã nhận đơn ${productId} x${quantity}`).catch(() => {});
      return order;
    },
  };
}
```

`orders.test.mjs`:

```javascript
import assert from 'node:assert/strict';
import { beforeEach, describe, it, mock } from 'node:test';
import { OutOfStockError, createOrderService } from './orders.mjs';

describe('place order', () => {
  let store;
  let mailer;
  let service;
  const request = { productId: 'tea', quantity: 2, email: 'lan@example.com' };

  beforeEach(() => {
    store = { getStock: mock.fn(async () => 5), saveOrder: mock.fn(async () => {}) };
    mailer = { send: mock.fn(async () => {}) };
    service = createOrderService({ store, mailer, now: () => new Date('2026-03-01T00:00:00Z') });
  });

  it('saves the order with its time', async () => {
    const order = await service.place(request);
    assert.deepEqual(order, { productId: 'tea', quantity: 2, createdAt: '2026-03-01T00:00:00.000Z' });
    assert.deepEqual(store.saveOrder.mock.calls[0].arguments, [order]);
  });

  it('confirms by email once', async () => {
    await service.place(request);
    assert.equal(mailer.send.mock.callCount(), 1);
    assert.equal(mailer.send.mock.calls[0].arguments[0], 'lan@example.com');
  });

  it('refuses when stock is too low, and saves nothing', async () => {
    store.getStock.mock.mockImplementation(async () => 1);
    await assert.rejects(service.place(request), OutOfStockError);
    assert.equal(store.saveOrder.mock.callCount(), 0);
    assert.equal(mailer.send.mock.callCount(), 0);
  });

  it('keeps the order when the email fails', async () => {
    mailer.send.mock.mockImplementation(async () => {
      throw new Error('smtp down');
    });
    await service.place(request);
    assert.equal(store.saveOrder.mock.callCount(), 1);
  });

  for (const quantity of [0, -1, 1.5, '2', undefined]) {
    it(`refuses quantity ${JSON.stringify(quantity)}`, async () => {
      await assert.rejects(service.place({ ...request, quantity }), RangeError);
      assert.equal(store.getStock.mock.callCount(), 0);
    });
  }
});
```

- `beforeEach` tạo mock **mới** cho mỗi test, nên số lần gọi không cộng dồn.
- Test thứ ba quan trọng nhất: hết hàng thì không chỉ báo lỗi, mà còn **không lưu gì** và không gửi mail.
- Email hỏng không được làm mất đơn hàng. Quy tắc đó giờ có một test bảo vệ.
- Vòng `for` tạo năm test, mỗi giá trị sai một test có tên riêng.

Chạy `node --test orders.test.mjs`, và dòng cuối là độ phủ của `orders.mjs`:

```
▶ place order
  ✔ saves the order with its time
  ✔ confirms by email once
  ✔ refuses when stock is too low, and saves nothing
  ✔ keeps the order when the email fails
  ✔ refuses quantity 0
  ✔ refuses quantity -1
  ✔ refuses quantity 1.5
  ✔ refuses quantity "2"
  ✔ refuses quantity undefined
✔ place order
ℹ orders.mjs | 100.00 |   100.00 |   80.00 |
```

Ba cột phần trăm là: dòng, nhánh, hàm. Hàm chưa được chạy là `now` mặc định, vì test luôn đưa đồng hồ của mình vào. Độ phủ cho biết chỗ **chưa** được chạy. 100% không có nghĩa là đúng: một test không có `assert` vẫn làm tăng con số này. Độ phủ trong Node.js 22 còn là tính năng thử nghiệm.

### Thời gian giả

`debounce` chỉ chạy hàm khi người dùng ngừng gõ 300 ms (`debounce.mjs`):

```javascript
// module: code under test
export function debounce(fn, ms) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}
```

`debounce.test.mjs`:

```javascript
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { debounce } from './debounce.mjs';

test('runs once, after the last call', (t) => {
  t.mock.timers.enable({ apis: ['setTimeout'] });
  const search = t.mock.fn();
  const debounced = debounce(search, 300);

  debounced('n');
  t.mock.timers.tick(299);
  debounced('no');
  t.mock.timers.tick(299);
  assert.equal(search.mock.callCount(), 0);

  t.mock.timers.tick(1);
  assert.deepEqual(search.mock.calls.map((call) => call.arguments), [['no']]);
});
```

`tick(299)` tua đồng hồ giả. Test chạy tức thì, và kiểm tra được đúng ranh giới 299 với 300 ms. `t.mock` tự khôi phục khi test kết thúc.

### Server thật

`server.test.mjs`:

```javascript
import assert from 'node:assert/strict';
import { once } from 'node:events';
import { createServer } from 'node:http';
import { after, before, test } from 'node:test';

function createApp() {
  return createServer((request, response) => {
    const found = request.url === '/health';
    response.writeHead(found ? 200 : 404, { 'content-type': 'application/json' });
    response.end(JSON.stringify(found ? { status: 'ok' } : { error: 'not found' }));
  });
}

let server;
let baseUrl;

before(async () => {
  server = createApp().listen(0);
  await once(server, 'listening');
  baseUrl = `http://127.0.0.1:${server.address().port}`;
});

after(() => server.close());

test('GET /health', async () => {
  const response = await fetch(`${baseUrl}/health`);
  assert.equal(response.status, 200);
  assert.deepEqual(await response.json(), { status: 'ok' });
});

test('an unknown path', async () => {
  const response = await fetch(`${baseUrl}/nope`);
  assert.equal(response.status, 404);
});
```

`listen(0)` xin hệ điều hành một cổng trống bất kỳ, nên nhiều bộ test chạy cùng lúc không đụng nhau. `before` và `after` chạy một lần cho cả file.

## Cùng làm (We Do): lưu hỏng thì sao?

Viết test: khi `store.saveOrder` ném lỗi, `place` phải thất bại và **không** gửi email.

```js
it('sends nothing when saving fails', async () => {
  store.saveOrder.mock.mockImplementation(async () => {
    ____;
  });
  await assert.____(service.place(request), /disk full/);
  assert.equal(____, 0);
});
```

Gợi ý: kiểm tra cuối đọc số lần gọi của mock nào?

Đáp án: `throw new Error('disk full')`; `rejects`; `mailer.send.mock.callCount()`.

## Tự làm (You Do)

1. Thêm quy tắc "một email chỉ được đặt tối đa 3 đơn mỗi ngày". Viết test **trước**.
2. Viết hàm `retry(fn, times)` và test nó bằng mock: lỗi hai lần rồi thành công. Kiểm tra số lần gọi.
3. Chạy `node --test --watch` rồi sửa code. Điều gì xảy ra khi lưu file?
4. Chỉ chạy những test có chữ "stock" trong tên. Tìm cờ `--test-name-pattern`.

Gợi ý bài 1: kho cần thêm `countOrders(email, day)`. Đồng hồ được đưa vào nên test chọn được ngày.

# Lỗi hay gặp

`misconceptions.mjs` chạy bốn bộ test, bộ nào cũng có vấn đề:

```
missing await on rejects: pass 1, fail 0
with await: pass 0, fail 1
assertion in a callback nobody waits for: pass 1, fail 0
shared state, second test depends on the first: pass 1, fail 1
```

1. **Thiếu `await` trước `assert.rejects`.** Hàm `save` không hề ném lỗi, nên test phải hỏng, nhưng nó vẫn đạt. Có `await` thì mới báo hỏng.
2. **Kiểm tra nằm trong callback không ai chờ.** Test xong trước khi callback chạy.
3. **Dùng chung trạng thái giữa các test.** Test thứ hai hỏng chỉ vì test thứ nhất chạy trước. Tạo dữ liệu trong `beforeEach`.
4. **Kiểm tra quá chi tiết cách làm.** `assert.equal(store.getStock.mock.callCount(), 1)` sẽ hỏng khi bạn thêm bộ nhớ đệm dù hành vi vẫn đúng. Kiểm tra kết quả, trừ khi số lần gọi *chính là* yêu cầu (như "gửi đúng một email").

# Tóm tắt

- Đưa phụ thuộc vào qua tham số để thay được bằng mock.
- Mock ở ranh giới; kiểm tra kết quả và tác dụng phụ quan trọng.
- `mock.timers` cho code có thời gian; `listen(0)` cho server.
- Mỗi test tự chuẩn bị dữ liệu và luôn `await`.
- Độ phủ chỉ ra chỗ thiếu test, không chứng minh code đúng.

Bài tiếp theo: `016-process-errors-shutdown`, khi cả tiến trình gặp chuyện.
