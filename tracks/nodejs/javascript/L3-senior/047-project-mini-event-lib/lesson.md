---
title: "Mini-project: thư viện sự kiện nhỏ có kiểu"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L3-senior/041-typescript-generics
  - tracks/nodejs/javascript/L3-senior/043-promise-combinators
  - tracks/nodejs/javascript/L3-senior/045-memory-references
status: verified
scene3d: null
sources:
  - https://nodejs.org/api/events.html
  - https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError
  - https://www.typescriptlang.org/docs/handbook/2/generics.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết `on`, `off`, `emit` với tên sự kiện và dữ liệu được kiểm tra kiểu.
2. Xử lý listener tự gỡ mình, listener bị lỗi, và listener chỉ chạy một lần.
3. Viết test cho từng trường hợp khó.
4. So sánh thư viện của mình với `EventEmitter` của Node.js.

# Giải thích

Khi có đơn hàng mới, cần gửi thư và cập nhật thống kê. Nếu hàm đặt hàng gọi thẳng cả hai thì nó phải biết về thư lẫn thống kê, và mỗi tính năng mới lại sửa nó.

**Event emitter** đảo chiều: hàm đặt hàng chỉ thông báo "có đơn mới". Ai quan tâm thì tự đăng ký. Hàm đăng ký gọi là **listener**.

Node.js có sẵn `EventEmitter`. Ta tự viết để ghép kiến thức của bài 041 (generic), 043 (`AbortSignal`) và 045 (gỡ listener để không rò rỉ).

## Kiểu của các sự kiện

Mô tả mọi sự kiện bằng một interface: tên thuộc tính là tên sự kiện, kiểu là dữ liệu đi kèm.

```typescript
interface ShopEvents {
  orderPlaced: { orderId: number; total: number };
  stockLow: string;
}
```

`Events[K]` lúc này là đúng loại dữ liệu của sự kiện `K`.

## Bốn câu hỏi thiết kế

1. Listener tự gỡ mình **trong lúc** đang `emit` thì sao?
2. Một listener ném lỗi thì những listener sau có chạy không?
3. Làm sao để người dùng khó quên gỡ listener?
4. Gõ nhầm tên sự kiện thì ai báo?

# Ví dụ

## Ví dụ mẫu (I Do)

### Bản ngây thơ và hai lỗi của nó

`naive.mjs`:

```javascript
class NaiveEmitter {
  listeners = {};
  on(name, listener) { (this.listeners[name] ??= []).push(listener); }
  off(name, listener) { this.listeners[name].splice(this.listeners[name].indexOf(listener), 1); }
  emit(name, payload) { this.listeners[name]?.forEach((listener) => listener(payload)); }
}

const calls = [];
const emitter = new NaiveEmitter();
const first = () => { calls.push('first'); emitter.off('x', first); };
emitter.on('x', first);
emitter.on('x', () => calls.push('second'));
emitter.on('x', () => calls.push('third'));
emitter.emit('x');
console.log(calls);

emitter.on('y', () => { throw new Error('mail server down'); });
emitter.on('y', () => calls.push('never reached'));
try {
  emitter.emit('y');
} catch (error) {
  console.log(error.message, '|', calls.at(-1));
}
```

```
[ 'first', 'third' ]
mail server down | third
```

- `second` không chạy: gỡ phần tử đầu khiến mảng dồn lên trong lúc `forEach` đang đi.
- Listener sau cái bị lỗi không bao giờ được gọi. Máy chủ thư hỏng làm mất luôn thống kê.

### Bản hoàn chỉnh

`emitter.ts`:

```typescript
type Listener<T> = (payload: T) => void;

export interface ListenOptions {
  once?: boolean;
  signal?: AbortSignal;
}

/** `Events` maps every event name to the type of its payload. */
export class Emitter<Events extends object> {
  readonly #listeners = new Map<keyof Events, Map<Listener<never>, ListenOptions>>();

  /** Start listening. Returns a function that stops listening. */
  on<K extends keyof Events>(name: K, listener: Listener<Events[K]>, options: ListenOptions = {}): () => void {
    const stop = () => this.off(name, listener);
    if (options.signal?.aborted) return stop;
    let group = this.#listeners.get(name);
    if (!group) this.#listeners.set(name, (group = new Map()));
    group.set(listener, options);
    options.signal?.addEventListener('abort', stop, { once: true });
    return stop;
  }

  off<K extends keyof Events>(name: K, listener: Listener<Events[K]>): void {
    const group = this.#listeners.get(name);
    group?.delete(listener);
    if (group?.size === 0) this.#listeners.delete(name);
  }

  /** Call every listener. One failing listener does not stop the others. */
  emit<K extends keyof Events>(name: K, payload: Events[K]): number {
    const group = [...(this.#listeners.get(name) ?? [])];
    const errors: unknown[] = [];
    for (const [listener, options] of group) {
      if (options.once) this.off(name, listener as Listener<Events[K]>);
      try {
        (listener as Listener<Events[K]>)(payload);
      } catch (error) {
        errors.push(error);
      }
    }
    if (errors.length > 0) throw new AggregateError(errors, `${errors.length} listener(s) of "${String(name)}" failed`);
    return group.length;
  }

  listenerCount(name: keyof Events): number {
    return this.#listeners.get(name)?.size ?? 0;
  }
}
```

Trả lời bốn câu hỏi:

1. `emit` chép danh sách ra mảng **trước khi** chạy. Thêm hay gỡ trong lúc chạy chỉ có tác dụng từ lần sau.
2. Mọi listener đều được chạy. Lỗi gom lại rồi ném một `AggregateError` ở cuối, nên không ai bị bỏ qua và lỗi cũng không bị nuốt.
3. `on` trả về hàm gỡ, và nhận thêm `once` cùng `signal`.
4. `K extends keyof Events` khiến `tsc` báo tên sai.

`Listener<never>` là kiểu chung để cất mọi listener vào một `Map`. Khi lấy ra, phải ép lại bằng `as`, vì TypeScript không theo dõi được "khóa nào đi với listener nào" bên trong `Map`. Hai phép ép này nằm kín trong lớp; chữ ký công khai vẫn chặt.

Nhóm rỗng được xóa khỏi `Map`, để tên sự kiện sinh động không tích tụ.

`demo.ts`:

```typescript
import { Emitter } from './emitter.ts';

interface ShopEvents {
  orderPlaced: { orderId: number; total: number };
  stockLow: string;
}

const shop = new Emitter<ShopEvents>();
const stopMail = shop.on('orderPlaced', ({ orderId }) => console.log(`mail: order ${orderId}`));
shop.on('orderPlaced', ({ total }) => console.log(`stats: +${total}`));
shop.on('stockLow', (product) => console.log(`first warning: ${product}`), { once: true });

shop.emit('orderPlaced', { orderId: 1, total: 30 });
stopMail();
shop.emit('orderPlaced', { orderId: 2, total: 5 });
console.log('called:', shop.emit('stockLow', 'pen'), shop.emit('stockLow', 'pen'));
```

```
mail: order 1
stats: +30
stats: +5
first warning: pen
called: 1 0
```

`samples/wrong_use.ts` dùng sai ba kiểu; `check_wrong_use.sh` cho thấy `tsc` bắt hết:

```typescript
import { Emitter } from '../emitter.ts';

const shop = new Emitter<{ orderPlaced: { orderId: number }; stockLow: string }>();
shop.emit('orderplaced', { orderId: 1 });
shop.emit('orderPlaced', { orderId: '1' });
shop.on('stockLow', (product) => product.toFixed(2));
```

```
samples/wrong_use.ts(4,11): error TS2345: Argument of type '"orderplaced"' is not assignable to parameter of type '"orderPlaced" | "stockLow"'.
samples/wrong_use.ts(5,28): error TS2322: Type 'string' is not assignable to type 'number'.
samples/wrong_use.ts(6,42): error TS2551: Property 'toFixed' does not exist on type 'string'. Did you mean 'fixed'?
```

Code chính qua kiểm tra (`check.sh`, với `tsconfig.json` và `package.json` như bài 039):

```
no type errors
```

### Test

`emitter.test.ts` có một test cho mỗi câu hỏi thiết kế:

```typescript
import assert from 'node:assert/strict';
import { test } from 'node:test';

import { Emitter } from './emitter.ts';
import { waitFor } from './you_do.ts';

const setup = () => {
  const calls: string[] = [];
  return { emitter: new Emitter<{ x: string; y: number }>(), calls };
};

test('listeners run in order with the payload', () => {
  const { emitter, calls } = setup();
  emitter.on('x', (text) => calls.push(`1${text}`));
  emitter.on('x', (text) => calls.push(`2${text}`));
  assert.equal(emitter.emit('x', 'a'), 2);
  assert.deepEqual(calls, ['1a', '2a']);
  assert.equal(emitter.emit('y', 1), 0);
});

test('a listener can remove itself without skipping the next one', () => {
  const { emitter, calls } = setup();
  const stop = emitter.on('x', () => { calls.push('first'); stop(); });
  emitter.on('x', () => calls.push('second'));
  emitter.emit('x', '');
  emitter.emit('x', '');
  assert.deepEqual(calls, ['first', 'second', 'second']);
});

test('one failing listener does not stop the others', () => {
  const { emitter, calls } = setup();
  emitter.on('x', () => { throw new Error('bad'); });
  emitter.on('x', () => calls.push('still runs'));
  assert.throws(() => emitter.emit('x', ''), (error: AggregateError) => error.errors[0].message === 'bad');
  assert.deepEqual(calls, ['still runs']);
});

test('once, signal and off all release the listener', () => {
  const { emitter } = setup();
  const controller = new AbortController();
  emitter.on('x', () => {}, { once: true });
  emitter.on('x', () => {}, { signal: controller.signal });
  emitter.emit('x', '');
  assert.equal(emitter.listenerCount('x'), 1);
  controller.abort();
  assert.equal(emitter.listenerCount('x'), 0);
  emitter.on('x', () => {}, { signal: controller.signal });
  assert.equal(emitter.listenerCount('x'), 0);
});

test('waitFor resolves once with the next payload', async () => {
  const { emitter } = setup();
  const next = waitFor(emitter, 'y');
  emitter.emit('y', 7);
  emitter.emit('y', 8);
  assert.equal(await next, 7);
  assert.equal(emitter.listenerCount('y'), 0);
});
```

## Cùng làm (We Do): chờ sự kiện bằng `await`

`waitFor(emitter, 'y')` trả Promise hoàn thành ở lần phát kế tiếp:

```typescript
export function waitFor<Events extends object, K extends keyof Events>(
  emitter: Emitter<Events>, name: K,
): Promise<____> {
  return new Promise((resolve) => {
    emitter.on(name, ____, { ____: true });
  });
}
```

Gợi ý: Promise mang theo dữ liệu kiểu gì? Sau lần phát đầu tiên, listener còn cần không?

Đáp án (`you_do.ts`):

```typescript
import type { Emitter } from './emitter.ts';

/** Exercise 1: `await` the next event. */
export function waitFor<Events extends object, K extends keyof Events>(
  emitter: Emitter<Events>, name: K,
): Promise<Events[K]> {
  return new Promise((resolve) => {
    emitter.on(name, resolve, { once: true });
  });
}
```

## Tự làm (You Do)

1. Thêm tham số `signal` cho `waitFor`: hủy thì Promise bị từ chối và listener được gỡ. Xem lại `fake.mjs` ở bài 043.
2. Thêm phương thức `onAny(listener)` nhận mọi sự kiện, với tham số là tên và dữ liệu. Viết test trước.
3. Đăng ký cùng một hàm hai lần cho một sự kiện thì hiện nay chạy mấy lần? `EventEmitter` của Node.js thì sao? Chọn một hành vi, ghi vào chú thích và viết test.
4. Khi nào nên dùng `EventEmitter` có sẵn thay cho thư viện này?

Gợi ý kiểm tra: bài 1 đúng khi `listenerCount` về 0 sau khi hủy. Bài 3: ở đây một lần, vì khóa của `Map` là chính hàm đó; `EventEmitter` gọi hai lần. Bài 4: khi cần làm việc với API của Node.js như stream, hoặc khi không muốn tự bảo trì.

# Lỗi hay gặp

## 1. Dùng sự kiện để lấy kết quả

`emit` không trả câu trả lời của listener. Cần kết quả thì gọi hàm. Sự kiện hợp với "có chuyện vừa xảy ra", không hợp với "hãy tính giúp tôi".

## 2. Quên rằng `emit` chạy đồng bộ

`emit` gọi listener lần lượt, ngay tại chỗ. Listener tính toán 2 giây thì hàm đặt hàng cũng đứng 2 giây. Listener `async` bị lỗi thì lỗi thành Promise bị từ chối, `emit` không bắt được.

Sửa: việc nặng đưa vào hàng đợi; listener `async` phải tự `try/catch`.

## 3. Đăng ký mà không gỡ

Một trang mở rồi đóng 100 lần để lại 100 listener, mỗi cái giữ cả trang trong bộ nhớ.

Sửa: giữ hàm gỡ mà `on` trả về, hoặc dùng chung một `signal` cho mọi listener của trang rồi `abort()` khi đóng.

# Tóm tắt

- Emitter tách nơi phát sinh sự kiện khỏi nơi xử lý.
- Interface sự kiện cộng generic: tên và dữ liệu đều được kiểm tra.
- Chép danh sách trước khi phát, để gỡ giữa chừng không gây sót.
- Một listener lỗi không được chặn các listener khác, và lỗi không được biến mất.
- Luôn cho người dùng một cách gỡ dễ nhớ.

Bài tiếp theo: `048-engine-internals`, vì sao thứ tự thuộc tính ảnh hưởng tốc độ.
