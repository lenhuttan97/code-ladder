---
title: "EventEmitter: phát và nghe sự kiện"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/003-commonjs-vs-esm
  - tracks/nodejs/javascript/L2-mid/024-classes
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/events.html  # on, once, off, emit, sự kiện error
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phát sự kiện bằng `emit` và đăng ký nghe bằng `on`, `once`.
- Tách phần "chuyện đã xảy ra" khỏi phần "phải làm gì khi đó".
- Xử lý sự kiện `error` để chương trình không dừng đột ngột.
- Gỡ listener để tránh rò rỉ bộ nhớ.

# Giải thích

Đơn hàng được đặt thì phải gửi email, trừ kho, ghi nhật ký. Gọi cả ba trong hàm đặt hàng thì mỗi lần thêm việc lại sửa hàm đó. **Sự kiện** đảo lại: hàm đặt hàng chỉ thông báo "có đơn mới", ai quan tâm thì tự nghe.

Rất nhiều thứ trong Node.js hoạt động như vậy: máy chủ HTTP phát `request`, stream phát `data` và `end`, `process` phát `exit`.

## 1. Các phương thức

| Phương thức | Việc |
|---|---|
| `emitter.on(name, listener)` | nghe mọi lần |
| `emitter.once(name, listener)` | nghe đúng một lần rồi tự gỡ |
| `emitter.off(name, listener)` | gỡ, phải đưa **đúng hàm** đã đăng ký |
| `emitter.emit(name, ...data)` | phát, kèm dữ liệu |

## 2. `emit` chạy đồng bộ

`emit` gọi lần lượt từng listener, **theo thứ tự đăng ký**, xong hết mới chạy dòng tiếp theo. Listener chậm thì chỗ phát cũng chậm. Listener ném lỗi thì các listener sau không chạy, và lỗi văng ra ở chỗ `emit`.

Phát khi chưa ai nghe thì không có gì xảy ra. Sự kiện không được giữ lại cho người đến sau.

## 3. Sự kiện `error` đặc biệt

Phát `error` mà **không ai nghe** thì Node.js ném lỗi đó và chương trình dừng. Đây là chủ ý: lỗi không được trôi qua im lặng. Emitter nào có thể phát `error` thì phải có listener cho nó.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `shop.js`

```js
import { EventEmitter } from "node:events";

class Shop extends EventEmitter {
  #stock = new Map([["bút", 2]]);

  buy(product) {
    const left = this.#stock.get(product) ?? 0;
    if (left === 0) {
      this.emit("error", new Error(`Hết hàng: ${product}`));
      return;
    }
    this.#stock.set(product, left - 1);
    this.emit("sold", { product, left: left - 1 });
  }
}

const shop = new Shop();
shop.on("sold", ({ product }) => console.log("Email: cảm ơn bạn đã mua", product));
shop.on("sold", ({ product, left }) => console.log("Kho:", product, "còn", left));
shop.once("sold", () => console.log("Đơn đầu tiên trong ngày!"));
shop.on("error", (error) => console.log("Cảnh báo:", error.message));

shop.buy("bút");
shop.buy("bút");
shop.buy("bút");
```

Kết quả:

```text
Email: cảm ơn bạn đã mua bút
Kho: bút còn 1
Đơn đầu tiên trong ngày!
Email: cảm ơn bạn đã mua bút
Kho: bút còn 0
Cảnh báo: Hết hàng: bút
```

Vì sao viết thế này?

- `Shop` không biết gì về email. Thêm việc mới là thêm một `on`, không sửa `buy`.
- Dữ liệu sự kiện là một object, sau này thêm trường không làm hỏng listener cũ.
- `once` chỉ chạy ở lần bán đầu.
- `#stock` là trường riêng của lớp, bên ngoài không sửa được.

## Cùng làm (We Do): `we_do_download.js`

Yêu cầu: lớp `Download` phát `progress` ba lần (30, 60, 100) rồi phát `done`. Bên nghe in tiến độ, và **ngừng nghe** sau khi vượt 50.

Điền các chỗ trống. Gợi ý: muốn gỡ thì phải có tên của hàm trong tay.

```js
class Download ____ EventEmitter {
  start() {
    for (const percent of [30, 60, 100]) {
      this.____("progress", percent);
    }
    this.emit("done");
  }
}

const download = new Download();
const show = (percent) => {
  console.log(`${percent}%`);
  if (percent > 50) download.____("progress", ____);
};
download.on("progress", ____);
```

Đáp án (`we_do_download.js`):

```js
import { EventEmitter } from "node:events";

class Download extends EventEmitter {
  start() {
    for (const percent of [30, 60, 100]) {
      this.emit("progress", percent);
    }
    this.emit("done");
  }
}

const download = new Download();
const show = (percent) => {
  console.log(`${percent}%`);
  if (percent > 50) download.off("progress", show);
};
download.on("progress", show);
download.on("done", () => console.log("Xong, còn", download.listenerCount("progress"), "người nghe"));
download.start();
```

Kết quả:

```text
30%
60%
Xong, còn 0 người nghe
```

`off("progress", (p) => ...)` với một hàm mũi tên viết lại y hệt sẽ không gỡ được gì: đó là một hàm khác.

## Tự làm (You Do)

1. **`you_do_1_order.js`** — đăng ký hai listener in `A`, `B`, rồi phát, rồi in `C`. Đoán thứ tự. Kết quả: `A B C`.
2. **`you_do_2_wait.js`** — hàm `once` của `node:events` trả về promise. Dùng `await once(emitter, "ready")` để chờ sự kiện được phát sau 10 ms, in dữ liệu. Kết quả: `cổng 3000`.
3. **`you_do_3_counter.js`** — đếm số lần mỗi sự kiện được phát từ danh sách `["login", "login", "logout"]`. Kết quả: `{ login: 2, logout: 1 }`.

# Lỗi hay gặp

## 1. Không nghe `error`

Sai (`broken_unhandled_error.js`):

```js
import { EventEmitter } from "node:events";

const connection = new EventEmitter();
connection.emit("error", new Error("mất kết nối"));
console.log("dòng này không chạy");
```

Lỗi thật:

```text
Error: mất kết nối
```

Vì sao: không có listener nào cho `error`. Cách sửa: `connection.on("error", handle)`. Quên điều này với stream hay kết nối mạng là nguyên nhân hay gặp khiến máy chủ sập.

## 2. Đăng ký sau khi đã phát

Đoạn này không in gì từ listener (`wrong_too_late.js`):

```js
import { EventEmitter } from "node:events";

const app = new EventEmitter();
console.log("Có người nghe:", app.emit("ready"));
app.on("ready", () => console.log("sẵn sàng"));
```

Kết quả:

```text
Có người nghe: false
```

Vì sao: sự kiện không được lưu lại. `emit` trả về `false` khi không ai nghe. Cách sửa: đăng ký trước, phát sau.

## 3. Đăng ký trong hàm chạy nhiều lần

Mỗi request gọi `db.on("error", ...)`: hàng nghìn listener dồn lại, Node.js cảnh báo `MaxListenersExceededWarning`. Cách sửa: đăng ký một lần lúc khởi động, hoặc `off` khi xong.

# Tóm tắt

- `on`, `once`, `off`, `emit`; listener chạy đồng bộ theo thứ tự đăng ký.
- Bên phát không cần biết ai nghe.
- `error` không ai nghe thì chương trình dừng.
- Muốn gỡ thì giữ lại tên hàm; đăng ký một lần.

Bài tiếp theo: `008-buffers` — dữ liệu dạng byte.
