---
title: "Chạy production: tắt êm, health check, giới hạn bộ nhớ"
track: nodejs/core
level: L3
prereqs:
  - tracks/nodejs/core/L2-mid/016-process-errors-shutdown
  - tracks/nodejs/core/L2-mid/020-cluster-pm2
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/getting-started/nodejs-the-difference-between-development-and-production
  - https://nodejs.org/api/process.html#signal-events
  - https://nodejs.org/api/http.html#serverclosecallback
  - https://nodejs.org/api/cli.html
  - https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết hai endpoint kiểm tra sức khỏe và nói nền tảng dùng mỗi cái để làm gì.
2. Tắt tiến trình mà không cắt ngang request đang chạy.
3. Đặt giới hạn bộ nhớ khớp với container.
4. Dùng `NODE_ENV` đúng phạm vi của nó.

# Giải thích

Trên máy bạn, dừng server là bấm `Ctrl+C`. Trên máy thật, mỗi lần triển khai là một lần tắt tiến trình cũ trong khi khách đang dùng.

## Hai câu hỏi về sức khỏe

| Endpoint | Câu hỏi | Trả lời "không" thì nền tảng |
|---|---|---|
| **liveness** (`/livez`) | Tiến trình còn chạy được không? | **Khởi động lại** nó |
| **readiness** (`/readyz`) | Có nên gửi khách tới không? | Tạm **ngừng gửi** request |

Trộn hai câu này rất nguy hiểm: database chết 30 giây mà liveness trả lỗi thì mọi tiến trình bị khởi động lại cùng lúc, và sự cố nhỏ thành lớn.

## Tắt êm

Nền tảng gửi tín hiệu `SIGTERM`, chờ một lúc (Kubernetes mặc định 30 giây), rồi giết hẳn bằng `SIGKILL`. Trong khoảng đó, ta cần:

1. báo "chưa sẵn sàng", để bộ cân bằng tải ngừng gửi khách mới;
2. chờ một chút cho tin đó lan đi;
3. ngừng nhận kết nối mới, làm nốt request đang chạy;
4. đóng database, rồi thoát.

## `NODE_ENV`

Tài liệu Node.js nói rõ: với bản thân Node.js, **không** có khác biệt giữa development và production. `NODE_ENV=production` chỉ là quy ước mà vài thư viện như Express đọc để bật bộ nhớ đệm và tắt thông báo lỗi chi tiết. Ở máy thật nên đặt nó, nhưng đừng để logic của bạn phụ thuộc vào nó.

# Ví dụ

## Ví dụ mẫu (I Do)

`server.mjs`:

```javascript
import { createServer } from 'node:http';

/** `checks` maps a dependency name to an async function that throws when it is down. */
export function createApp({ checks = {}, log = console.log } = {}) {
  let shuttingDown = false;

  async function ready() {
    if (shuttingDown) return { ok: false, reason: 'shutting down' };
    for (const [name, check] of Object.entries(checks)) {
      try {
        await check();
      } catch {
        return { ok: false, reason: name };
      }
    }
    return { ok: true };
  }

  const server = createServer(async (request, response) => {
    const send = (status, body) => {
      response.writeHead(status, { 'content-type': 'application/json' });
      response.end(JSON.stringify(body));
    };
    if (request.url === '/livez') return send(200, { ok: true });
    if (request.url === '/readyz') {
      const state = await ready();
      return send(state.ok ? 200 : 503, state);
    }
    if (request.url === '/slow') await new Promise((resolve) => setTimeout(resolve, 200));
    return send(200, { hello: 'world' });
  });

  /** Stop taking traffic, finish the running requests, then give up after `timeoutMs`. */
  async function shutdown({ drainMs = 0, timeoutMs = 5000 } = {}) {
    if (shuttingDown) return;
    shuttingDown = true;
    log('not ready any more');
    await new Promise((resolve) => setTimeout(resolve, drainMs));
    const force = setTimeout(() => server.closeAllConnections(), timeoutMs);
    await new Promise((resolve) => {
      server.close(resolve);
      server.closeIdleConnections();
    });
    clearTimeout(force);
    log('all requests finished');
  }

  return { server, shutdown };
}
```

- `/livez` không hỏi database. Tiến trình trả lời được là nó còn sống.
- `/readyz` trả tên phụ thuộc bị lỗi, **không** trả nội dung lỗi, vì nội dung đó có thể chứa địa chỉ và mật khẩu.
- `closeIdleConnections` đóng các kết nối keep-alive đang rảnh. Thiếu nó, `server.close` có thể chờ rất lâu.
- `timeoutMs` là hạn chót: một request treo không được giữ tiến trình mãi. Hạn này phải ngắn hơn thời gian chờ của nền tảng.

`samples/main.mjs` nối tín hiệu với hàm tắt:

```javascript
import { createApp } from '../server.mjs';

const { server, shutdown } = createApp();
for (const signal of ['SIGTERM', 'SIGINT']) {
  process.on(signal, async () => {
    await shutdown({ drainMs: 50 });
    process.exitCode = 0;
  });
}
server.listen(Number(process.env.PORT ?? 0), () => console.log(`port ${server.address().port}`));
```

`shutdown_demo.mjs` chạy server ở tiến trình con, gửi `SIGTERM` khi có request chậm đang chạy:

```javascript
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { createInterface } from 'node:readline';

const child = spawn(process.execPath, ['samples/main.mjs']);
const lines = createInterface({ input: child.stdout });
const [first] = await once(lines, 'line');
const base = `http://localhost:${first.split(' ')[1]}`;
lines.on('line', (line) => console.log('server:', line));

const slow = fetch(`${base}/slow`).then((r) => r.status);
await new Promise((resolve) => setTimeout(resolve, 50));
child.kill('SIGTERM');
await new Promise((resolve) => setTimeout(resolve, 20));
console.log('readyz during shutdown:', (await fetch(`${base}/readyz`)).status);
console.log('slow request still answered:', await slow);
const [code] = await once(child, 'exit');
console.log('exit code:', code);
```

```
server: not ready any more
readyz during shutdown: 503
slow request still answered: 200
server: all requests finished
exit code: 0
```

Trong lúc tắt, `/readyz` trả 503 nên khách mới đi nơi khác. Request chậm vẫn nhận được 200. Mã thoát 0 báo là tắt bình thường.

### Giới hạn bộ nhớ

```bash
show='console.log(Math.round(require("node:v8").getHeapStatistics().heap_size_limit / 1024 / 1024 / 50) * 50)'
echo "with --max-old-space-size=512, limit is about $(node --max-old-space-size=512 -e "$show") MB"
echo "same with NODE_OPTIONS: $(NODE_OPTIONS=--max-old-space-size=512 node -e "$show") MB"
```

```
with --max-old-space-size=512, limit is about 550 MB
same with NODE_OPTIONS: 550 MB
```

Giới hạn thật cao hơn số bạn đặt một chút, vì cộng thêm vùng trẻ. Container có 1 GB thì đặt khoảng 750 MB cho heap, chừa chỗ cho `Buffer` và phần còn lại của tiến trình. Đặt heap lớn hơn container thì hệ điều hành giết tiến trình mà Node.js không kịp nói gì.

## Cùng làm (We Do): cài phụ thuộc cho máy thật

Bản chạy thật không cần công cụ test. Điền chỗ trống:

```bash
npm ____ --omit=____
```

Gợi ý: một lệnh vừa theo đúng lockfile vừa bỏ `devDependencies`.

Đáp án là `npm ci --omit=dev`. `node_env.sh` so hai cách cài:

```
default: undefined
development: lib tool
production:  lib
```

Dòng đầu cho thấy `NODE_ENV` mặc định **không** có giá trị nào, chứ không phải `development`.

## Tự làm (You Do)

1. Thêm bước đóng kết nối database vào `shutdown`. Nó phải chạy trước hay sau khi các request xong?
2. Test ứng dụng khi một phụ thuộc bị chết: `/readyz` và `/livez` phải trả gì?
3. Nền tảng chờ 30 giây sau `SIGTERM`. Request dài nhất của bạn mất 40 giây. Bạn đổi gì?

Lời giải bài 1: sau, vì request đang chạy còn cần database.

Lời giải bài 2 nằm trong `server.test.mjs`:

```javascript
import assert from 'node:assert/strict';
import { once } from 'node:events';
import { test } from 'node:test';

import { createApp } from './server.mjs';

async function start(options) {
  const app = createApp({ log: () => {}, ...options });
  app.server.listen(0);
  await once(app.server, 'listening');
  app.get = (path) => fetch(`http://localhost:${app.server.address().port}${path}`);
  return app;
}

test('a dependency that is down makes the app not ready, but still alive', async () => {
  const app = await start({ checks: { database: async () => { throw new Error('down: password=x'); } } });
  const ready = await app.get('/readyz');
  assert.equal(ready.status, 503);
  assert.deepEqual(await ready.json(), { ok: false, reason: 'database' });
  assert.equal((await app.get('/livez')).status, 200);
  await app.shutdown();
});

test('shutdown waits for running requests', async () => {
  const app = await start();
  const slow = app.get('/slow');
  await new Promise((resolve) => setTimeout(resolve, 30));
  await app.shutdown();
  assert.equal((await slow).status, 200);
});

test('shutdown gives up after the timeout', async () => {
  const app = await start();
  const slow = app.get('/slow').then(() => 'answered', () => 'cut off');
  await new Promise((resolve) => setTimeout(resolve, 30));
  await app.shutdown({ timeoutMs: 20 });
  assert.equal(await slow, 'cut off');
});
```

Lời giải bài 3: tăng thời gian chờ của nền tảng lên trên 40 giây, hoặc tốt hơn là chuyển việc dài sang hàng đợi và trả lời ngay.

# Lỗi hay gặp

## 1. Không xử lý `SIGTERM`

```bash
# The shell reports 128 + 15 when SIGTERM kills a process that does not handle it.
node -e 'setInterval(() => {}, 1000)' &
sleep 0.3
kill -TERM $!
wait $! 2> /dev/null
echo "exit code $?"
exit 1
```

```
exit code 143
```

Vì sao: hành vi mặc định là chết ngay. 143 là 128 + 15. Request đang chạy bị cắt.

Sửa: đăng ký `process.on('SIGTERM', ...)`. Trong container, chạy `node server.mjs` trực tiếp thay vì qua `npm start`, để tín hiệu tới đúng tiến trình.

## 2. Che lỗi dựa vào `NODE_ENV`

```javascript
function handleError(error, env) {
  if (env === 'production') return { status: 500, body: 'Something went wrong' };
  return { status: 500, body: error.stack.split('\n')[0] };
}

const error = new Error('connect failed for postgresql://app:s3cret@db');
for (const env of ['production', 'Production', undefined]) console.log(env, '->', handleError(error, env).body);
```

```
production -> Something went wrong
Production -> Error: connect failed for postgresql://app:s3cret@db
undefined -> Error: connect failed for postgresql://app:s3cret@db
```

Vì sao: chỉ cần viết hoa chữ P hoặc quên đặt biến là mật khẩu lộ ra cho khách.

Sửa: mặc định an toàn, luôn trả thông báo chung và ghi chi tiết vào log. Muốn xem chi tiết khi phát triển thì bật một cờ riêng, như `SHOW_ERRORS=true`.

## 3. Đưa database vào liveness

Database chậm 1 phút, nền tảng khởi động lại mọi tiến trình, và khi database hồi phục thì bị dội hàng nghìn kết nối mới.

Sửa: phụ thuộc bên ngoài chỉ nằm trong readiness. Ngay cả ở đó cũng nên cân nhắc: nếu mọi tiến trình đều "chưa sẵn sàng", khách sẽ không vào được đâu cả.

# Tóm tắt

- Liveness: có cần khởi động lại không. Readiness: có nên gửi khách tới không.
- Tắt êm: báo chưa sẵn sàng, chờ, làm nốt, đóng tài nguyên, thoát, có hạn chót.
- Giới hạn heap thấp hơn bộ nhớ container.
- `npm ci --omit=dev` cho bản chạy thật.
- `NODE_ENV` là quy ước của thư viện; mặc định của bạn phải luôn an toàn.

Bài tiếp theo: `029-module-loader-internals`, Node.js tìm và nạp module thế nào.
