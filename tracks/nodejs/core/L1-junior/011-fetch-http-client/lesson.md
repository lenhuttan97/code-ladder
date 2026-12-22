---
title: "Gọi HTTP bằng fetch"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/010-http-module-server
  - tracks/nodejs/javascript/L2-mid/030-async-await
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/getting-started/fetch
  - https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch  # không báo lỗi với 404/500
  - https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Gọi API bằng `fetch` có sẵn trong Node.js, gửi và nhận JSON.
- Kiểm tra `response.ok` thay vì tin rằng `fetch` tự báo lỗi.
- Đặt timeout bằng `AbortSignal.timeout`.
- Gọi nhiều API cùng lúc và chịu được khi một cái hỏng.

# Giải thích

Bài 010 đứng ở phía trả lời. Server thật cũng phải gọi server khác: cổng thanh toán, dịch vụ bản đồ. Node.js có sẵn `fetch`, giống hệt trong trình duyệt.

## 1. Hai bước chờ

```js
const response = await fetch(url);   // có mã trạng thái và header
const data = await response.json();  // đọc và phân tích nội dung
```

Nội dung là stream nên bước hai cũng phải `await`, và chỉ đọc được **một lần**.

## 2. `fetch` chỉ ném lỗi khi không có phản hồi

404 và 500 vẫn là phản hồi hợp lệ: `fetch` không ném gì. Phải tự kiểm tra `response.ok` (đúng khi mã từ 200 tới 299). `fetch` chỉ ném khi mất mạng, sai địa chỉ, hoặc bị hủy.

## 3. Timeout

`fetch` không có timeout ngắn sẵn. Thêm `signal: AbortSignal.timeout(2000)`: quá 2 giây thì hủy và ném lỗi có `name` là `"TimeoutError"`.

## 4. Gửi dữ liệu

```js
await fetch(url, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ title: "Học fetch" }),
});
```

`body` phải là chuỗi (hoặc byte), không phải object. Thiếu `Content-Type`, nhiều server không chịu đọc là JSON.

# Ví dụ

Các ví dụ gọi `fake-api.js`, một server nhỏ trong `code/` tự mở trên cổng trống, nên không cần mạng.

## Ví dụ mẫu (I Do): `client.js`

```js
export async function getJson(url, { timeout = 2000 } = {}) {
  let response;
  try {
    response = await fetch(url, { signal: AbortSignal.timeout(timeout) });
  } catch (error) {
    const reason = error.name === "TimeoutError" ? "quá giờ" : "không kết nối được";
    throw new Error(`Gọi API thất bại: ${reason}`, { cause: error });
  }
  if (!response.ok) {
    throw new Error(`API trả về ${response.status}`);
  }
  return response.json();
}
```

Dùng nó, file `show_weather.js`:

```js
import { getJson } from "./client.js";
import { startFakeApi } from "./fake-api.js";

const api = await startFakeApi();

async function show(path, options) {
  try {
    const { city, celsius } = await getJson(api.url + path, options);
    console.log(`${city}: ${celsius} độ`);
  } catch (error) {
    console.log(error.message);
  }
}

await show("/weather?city=hue");
await show("/weather?city=atlantis");
await show("/slow", { timeout: 50 });
api.close();
await show("/weather?city=hue");
```

```text
Huế: 31 độ
API trả về 404
Gọi API thất bại: quá giờ
Gọi API thất bại: không kết nối được
```

Vì sao viết thế này?

- Ba kiểu hỏng cho ba thông báo khác nhau; người trực đọc là biết nhìn vào đâu.
- `cause: error` giữ lỗi gốc để xem chi tiết khi cần.
- Kiểm tra `ok` **trước** `json()`: trang lỗi 502 thường là HTML, đọc như JSON sẽ ra một lỗi cú pháp khó hiểu.
- Timeout là mặc định của hàm, chỗ gọi không quên được.

## Cùng làm (We Do): `we_do_parallel.js`

Yêu cầu: lấy thời tiết ba thành phố **cùng lúc**; một thành phố hỏng thì vẫn hiện hai thành phố kia.

Điền các chỗ trống. Gợi ý: `Promise.all` dừng ngay khi có một lỗi. Hàm nào chờ hết rồi báo từng kết quả?

```js
const results = await Promise.____(
  cities.map((city) => getJson(____)),
);
for (const [i, result] of results.entries()) {
  if (result.status === "____") {
    console.log(result.value.city, result.value.celsius);
  } else {
    console.log(cities[i], "-", result.____.message);
  }
}
```

Đáp án (`we_do_parallel.js`):

```js
import { getJson } from "./client.js";
import { startFakeApi } from "./fake-api.js";

const api = await startFakeApi();
const cities = ["hue", "atlantis", "vinh"];

const results = await Promise.allSettled(
  cities.map((city) => getJson(`${api.url}/weather?city=${encodeURIComponent(city)}`)),
);
for (const [i, result] of results.entries()) {
  if (result.status === "fulfilled") {
    console.log(result.value.city, result.value.celsius);
  } else {
    console.log(cities[i], "-", result.reason.message);
  }
}
api.close();
```

Kết quả:

```text
Huế 31
atlantis - API trả về 404
Vinh 33
```

Ba lời gọi chạy cùng lúc nên tổng thời gian bằng cái chậm nhất, không phải tổng cộng. `encodeURIComponent` giữ nguyên ý nghĩa của tên có dấu cách hay `&`.

## Tự làm (You Do)

1. **`you_do_1_post.js`** — viết `postJson(url, data)` gửi JSON, trả về nội dung nhận được. `/echo` của API giả trả lại đúng thứ bạn gửi. Gửi `{ title: "Học fetch" }`. Kết quả: `{ title: 'Học fetch' }`.
2. **`you_do_2_retry.js`** — `/flaky` báo 503 hai lần đầu, lần ba thành công. Viết `withRetry(action, attempts)` thử lại tới khi được. In số lần thử và kết quả. Kết quả: `3 { status: 'ok' }`.
3. **`you_do_3_time.js`** — gọi `/wait` (100 ms) ba lần nối tiếp và ba lần cùng lúc. In `nối tiếp chậm hơn: true`.

# Lỗi hay gặp

## 1. Không kiểm tra `ok`

Đoạn này không báo lỗi mà ra `undefined` (`wrong_no_ok.js`):

```js
import { startFakeApi } from "./fake-api.js";

const api = await startFakeApi();
const response = await fetch(`${api.url}/weather?city=atlantis`);
const data = await response.json();
console.log(`${data.city}: ${data.celsius} độ`);
api.close();
```

Kết quả:

```text
undefined: undefined độ
```

Vì sao: 404 kèm `{"error": ...}` vẫn đọc được như thường. Cách sửa: `if (!response.ok) throw ...`.

## 2. Đọc nội dung hai lần

Sai (`broken_read_twice.js`):

```js
const response = new Response('{"a": 1}');
await response.text();
await response.json();
```

Lỗi thật:

```text
TypeError: Body is unusable: Body has already been read
```

Vì sao: nội dung là stream, đọc xong là hết. Hay gặp khi thêm `console.log(await response.text())` để tìm lỗi. Cách sửa: đọc một lần, cất vào biến.

## 3. Gửi object làm `body`

`body: { title: "x" }` thành chuỗi `[object Object]`, server báo JSON sai. Cách sửa: `JSON.stringify`.

# Tóm tắt

- `await fetch`, kiểm `response.ok`, rồi `await response.json()`.
- `fetch` chỉ ném khi không có phản hồi hoặc bị hủy.
- Luôn có `AbortSignal.timeout`.
- `Promise.allSettled` khi muốn giữ kết quả của những cái thành công.

Bài tiếp theo: `012-project-static-server` — ghép stream và http thành server file tĩnh.
