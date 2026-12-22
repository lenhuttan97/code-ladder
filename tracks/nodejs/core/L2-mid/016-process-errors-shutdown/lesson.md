---
title: "Lỗi tiến trình và tắt êm"
track: nodejs/core
level: L2
prereqs:
  - tracks/nodejs/core/L2-mid/014-logging-pino
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/process.html#event-uncaughtexception
  - https://nodejs.org/docs/latest-v22.x/api/process.html
  - https://nodejs.org/docs/latest-v22.x/api/http.html#servercloseidleconnections
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dự đoán mã thoát của tiến trình trong từng tình huống.
2. Giải thích vì sao sau `uncaughtException` phải thoát thay vì chạy tiếp.
3. Viết phần tắt êm: ngừng nhận request mới, làm nốt việc dở, đóng kết nối, rồi thoát.
4. Đặt giới hạn thời gian cho việc tắt.

# Giải thích

Bài 014 ghi log những gì xảy ra trong chương trình. Bài này nói về lúc chính **tiến trình** kết thúc. Có hai kiểu:

- **Ngoài ý muốn**: một lỗi không ai bắt.
- **Có người yêu cầu**: mỗi lần triển khai bản mới, Docker, Kubernetes hay systemd gửi tín hiệu `SIGTERM`, chờ một lúc (Docker mặc định 10 giây), rồi mới giết hẳn bằng `SIGKILL`. Phím `Ctrl+C` gửi `SIGINT`.

Không xử lý `SIGTERM` thì tiến trình tắt ngay lập tức. Khách đang bấm "Thanh toán" lúc đó nhận về lỗi mất kết nối, còn đơn hàng thì có thể đã lưu một nửa.

## Lỗi không ai bắt

Khi một lỗi lọt tới tận ngoài cùng, chương trình đang ở trạng thái **không rõ**: có thể một biến đã đổi mà biến kia chưa, một khóa chưa được mở. Chạy tiếp là phục vụ khách bằng dữ liệu có thể đã hỏng. Cách đúng: ghi log, tắt êm, và để công cụ quản lý khởi động một tiến trình **mới, sạch**.

`uncaughtException` là cơ hội ghi lại lời cuối, không phải là một `catch` khổng lồ.

# Ví dụ

## Ví dụ mẫu (I Do)

### Mã thoát

```javascript
import { spawnSync } from 'node:child_process';

function run(label, code) {
  const { status, stdout, stderr } = spawnSync(process.execPath, ['--input-type=module', '-e', code], { encoding: 'utf8' });
  const reason = stderr.split('\n').find((line) => /^\w*Error/.test(line)) ?? '';
  console.log(`${label}: exit code ${status} ${stdout.trim().replaceAll('\n', ' | ')} ${reason}`.trim());
}

run('normal end', "console.log('done')");
run('uncaught exception', "setTimeout(() => { throw new Error('boom'); }, 1); setTimeout(() => console.log('never'), 50)");
run('unhandled rejection', "Promise.reject(new Error('lost')); setTimeout(() => console.log('never'), 50)");
run('process.exitCode', "process.exitCode = 3; setTimeout(() => console.log('still finishes'), 5)");
run('process.exit', "setTimeout(() => console.log('never'), 5); process.exit(3)");
```

Kết quả của `crash.mjs`:

```
normal end: exit code 0 done
uncaught exception: exit code 1  Error: boom
unhandled rejection: exit code 1  Error: lost
process.exitCode: exit code 3 still finishes
process.exit: exit code 3
```

- Lỗi không bắt và Promise không ai bắt đều cho mã 1, và chương trình dừng ngay.
- `process.exitCode = 3` đặt mã nhưng để việc đang dở chạy xong. `process.exit(3)` cắt ngang tất cả, kể cả log chưa kịp ghi. Ưu tiên cách đầu.

### Tắt êm

`shutdown.mjs`:

```javascript
// module: reusable graceful shutdown
export function setUpShutdown({ server, cleanUp = async () => {}, timeout = 10_000, log = console.log }) {
  let stopping = false;

  async function stop(reason, exitCode) {
    if (stopping) {
      return;
    }
    stopping = true;
    log(`stopping: ${reason}`);
    setTimeout(() => {
      log('took too long, forcing exit');
      process.exit(1);
    }, timeout).unref();

    const sweep = setInterval(() => server.closeIdleConnections(), 50);
    await new Promise((resolve) => server.close(resolve));
    clearInterval(sweep);
    await cleanUp();
    log('stopped cleanly');
    process.exitCode = exitCode;
  }

  process.on('SIGTERM', () => stop('SIGTERM', 0));
  process.on('SIGINT', () => stop('SIGINT', 0));
  process.on('uncaughtException', (error) => stop(`uncaught ${error.message}`, 1));
}
```

Thứ tự các bước là phần quan trọng:

1. `stopping` chặn việc tắt hai lần khi người dùng bấm `Ctrl+C` liên tục.
2. Hẹn giờ thoát cưỡng bức. `.unref()` để cái hẹn này không tự nó giữ tiến trình sống.
3. `server.close` ngừng nhận kết nối mới và **chờ** các kết nối đang mở. Trình duyệt giữ kết nối lại để dùng tiếp (keep-alive), nên sau khi trả lời xong, kết nối vẫn mở và `close` vẫn chờ. Vì vậy cứ 50 ms ta đóng những kết nối vừa thành rảnh. Gọi `closeIdleConnections` **một lần** là chưa đủ: lúc đó request còn đang chạy nên kết nối chưa rảnh.
4. Đóng cơ sở dữ liệu **sau cùng**, vì các request dở dang còn cần nó.
5. Đặt `exitCode` rồi để tiến trình tự kết thúc khi không còn việc.

Server dùng nó (`app.mjs`), mỗi request mất 150 ms:

```javascript
// module: a server that uses setUpShutdown
import { createServer } from 'node:http';
import { setTimeout as wait } from 'node:timers/promises';
import { setUpShutdown } from './shutdown.mjs';

const server = createServer(async (request, response) => {
  if (request.url === '/crash') {
    setTimeout(() => { throw new Error('bug'); }, 1);
  }
  await wait(request.url === '/stuck' ? 60_000 : 150);
  response.end('order saved');
});

const heartbeat = setInterval(() => {}, 1000);
setUpShutdown({
  server,
  timeout: 400,
  cleanUp: async () => {
    clearInterval(heartbeat);
    console.log('database closed');
  },
});
server.listen(0, '127.0.0.1', () => console.log(server.address().port));
```

`demo.mjs` thử ba tình huống thật: gửi request, rồi gửi tín hiệu khi request đang chạy.

```
== SIGTERM during a request: exit code 0
  request in progress: order saved
  stopping: SIGTERM
  (new request while stopping: refused)
  database closed
  stopped cleanly
== a request that never ends: exit code 1
  request in progress: connection lost
  stopping: SIGTERM
  (new request while stopping: refused)
  took too long, forcing exit
== a bug: exit code 1
  request in progress: order saved
  stopping: uncaught bug
  database closed
  stopped cleanly
```

- **Tình huống 1**: request dở dang vẫn nhận `order saved`, request mới bị từ chối, mã thoát 0.
- **Tình huống 2**: request treo mãi, nên sau 400 ms phải thoát cưỡng bức với mã 1.
- **Tình huống 3**: có bug. Request khác vẫn được trả lời, nhưng mã 1 cho công cụ quản lý biết đây là sự cố.

## Cùng làm (We Do): thêm hàng đợi công việc

Ứng dụng còn có một `worker` đang xử lý hàng đợi, với phương thức `worker.stop()` chờ xong việc hiện tại. Điền thứ tự:

```js
cleanUp: async () => {
  await ____;
  await ____;
}
```

với hai việc `database.close()` và `worker.stop()`.

Gợi ý: việc đang xử lý trong worker có cần cơ sở dữ liệu không?

Đáp án: `worker.stop()` trước, `database.close()` sau. Quy tắc chung: đóng theo thứ tự **ngược** với lúc mở.

## Tự làm (You Do)

1. Thêm địa chỉ `/ready` trả về 503 ngay khi bắt đầu tắt, để bộ cân bằng tải ngừng gửi khách tới.
2. Bấm `Ctrl+C` lần thứ hai thì thoát ngay lập tức. Sửa hàm nào?
3. Chạy `node app.mjs`, tìm số tiến trình bằng `pgrep -f app.mjs`, rồi gửi `kill <số>`. So với `kill -9 <số>`.

Gợi ý: (1) xuất trạng thái `stopping` ra ngoài. (2) Khi `stopping` đã là `true` và lý do là `SIGINT` thì gọi `process.exit(1)`. (3) `-9` là `SIGKILL`: không chương trình nào bắt được, nên không có dòng log nào.

# Lỗi hay gặp

1. **`process.on('uncaughtException', console.error)` rồi chạy tiếp.** Chương trình không chết nhưng có thể đã hỏng, và lỗi thành chuyện thường ngày. Ghi log rồi thoát.
2. **Dùng `process.exit()` trong hàm xử lý `SIGTERM`.** Request đang chạy mất ngay, chẳng khác gì không xử lý.
3. **Quên giới hạn thời gian.** Một request treo làm tiến trình không bao giờ tắt, cho tới khi bị `SIGKILL` và mất luôn phần dọn dẹp.
4. **Chạy qua `npm start` trong Docker.** `npm` là tiến trình nhận tín hiệu, và việc nó chuyển tiếp không phải lúc nào cũng như ý. Chạy thẳng: `CMD ["node", "app.mjs"]`.

# Tóm tắt

- Lỗi không bắt cho mã thoát 1; hãy ghi log và thoát, đừng cố chạy tiếp.
- `SIGTERM` là lời báo trước. Dùng nó để làm nốt việc dở.
- Ngừng nhận mới, chờ request, dọn dẹp ngược thứ tự mở, rồi thoát.
- Luôn có giới hạn thời gian.
- Dùng `process.exitCode`, tránh `process.exit()`.

Bài tiếp theo: `017-project-log-cli`, công cụ đọc log có test và log có cấu trúc.
