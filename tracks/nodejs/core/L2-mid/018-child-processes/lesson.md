---
title: "Tiến trình con: gọi chương trình khác từ Node.js"
track: nodejs/core
level: L2
prereqs:
  - tracks/nodejs/core/L1-junior/009-streams
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/child_process.html
  - https://nodejs.org/docs/latest-v22.x/api/child_process.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng giữa `execFile`, `spawn` và `fork`.
2. Đưa dữ liệu vào `stdin`, đọc `stdout`, `stderr` và mã thoát.
3. Giải thích và tránh lỗ hổng chèn lệnh (command injection).
4. Giới hạn thời gian và xử lý khi chương trình không tồn tại.

# Giải thích

Nhiều việc đã có sẵn chương trình làm rất tốt: `ffmpeg` đổi video, `git` quản lý mã nguồn, `pg_dump` sao lưu dữ liệu. Node.js gọi chúng như một **tiến trình con**: chương trình riêng, bộ nhớ riêng, chạy song song với bạn.

Hai bên nói chuyện qua ba ống, và chúng chính là stream của bài 009:

```text
Node.js ── stdin ──> chương trình ── stdout ──> Node.js   (kết quả)
                                  └─ stderr ──> Node.js   (thông báo, lỗi)
                                  └─ mã thoát              (0 là thành công)
```

| Hàm | Dùng khi |
|---|---|
| `execFile` | chạy xong mới cần kết quả, đầu ra nhỏ (mặc định giới hạn 1 MB) |
| `spawn` | đầu ra lớn hoặc cần đọc dần; chạy lâu |
| `fork` | chạy một file Node.js khác và trao đổi tin nhắn |
| `exec` | chạy một câu lệnh **qua shell**; tránh dùng, lý do ở dưới |

Mỗi tiến trình con tốn vài chục mili giây để khởi động và bộ nhớ riêng, nên đừng tạo một cái cho mỗi request.

# Ví dụ

## Ví dụ mẫu (I Do)

### Chờ kết quả, và đọc dần

```javascript
import { execFile, spawn } from 'node:child_process';
import { promisify } from 'node:util';

const { stdout } = await promisify(execFile)('git', ['--version']);
console.log('execFile:', stdout.startsWith('git version'));

const child = spawn(process.execPath, ['-e', 'for (let i = 1; i <= 3; i += 1) console.log(`line ${i}`)']);
for await (const chunk of child.stdout) {
  process.stdout.write(chunk);
}
console.log('exit code:', child.exitCode ?? (await new Promise((resolve) => child.on('close', resolve))));
```

Kết quả của `demo.mjs`:

```
execFile: true
line 1
line 2
line 3
exit code: 0
```

Tham số luôn là một **mảng**, mỗi phần tử một tham số. Không cần thêm dấu nháy cho tên file có khoảng trắng. `process.execPath` là đường dẫn tới chính `node` đang chạy.

### Đủ cả ba ống

```javascript
import { spawn } from 'node:child_process';
import { text } from 'node:stream/consumers';

function run(command, args, input = '') {
  const child = spawn(command, args);
  const exit = new Promise((resolve, reject) => {
    child.on('error', reject);
    child.on('close', (code, signal) => resolve({ code, signal }));
  });
  child.stdin.on('error', () => {});
  child.stdin.end(input);
  return Promise.all([exit, text(child.stdout), text(child.stderr)])
    .then(([status, stdout, stderr]) => ({ ...status, stdout, stderr }));
}

console.log((await run('sort', ['-n'], '10\n9\n100\n')).stdout.trim().split('\n'));

const failed = await run('ls', ['/khong-co']);
console.log('code', failed.code, '| stderr has text:', failed.stderr.length > 0);

await run('lenh-khong-co', []).catch((error) => console.log(error.code, error.path));
```

Kết quả của `pipe.mjs`:

```
[ '9', '10', '100' ]
code 2 | stderr has text: true
ENOENT lenh-khong-co
```

- `child.stdin.end(input)` gửi dữ liệu rồi **đóng** ống. Quên đóng thì `sort` chờ mãi.
- Đọc `stdout` và `stderr` **cùng lúc**. Nếu không ai đọc một ống, nó đầy và chương trình con đứng lại.
- Chương trình không tồn tại thì có sự kiện `error` (`ENOENT`), không phải mã thoát.
- Chờ `close` chứ không phải `exit`: khi `exit` xảy ra, dữ liệu trong ống có thể chưa đọc hết.

### Lỗ hổng chèn lệnh

Người dùng gửi tên file là `menu.txt; echo HACKED`:

```javascript
import { exec, execFile } from 'node:child_process';
import { promisify } from 'node:util';

const fileName = 'menu.txt; echo HACKED';

const shell = await promisify(exec)(`echo reading ${fileName}`);
console.log('exec:    ', JSON.stringify(shell.stdout));

const direct = await promisify(execFile)('echo', ['reading', fileName]);
console.log('execFile:', JSON.stringify(direct.stdout));
```

Kết quả của `injection.mjs`:

```
exec:     "reading menu.txt\nHACKED\n"
execFile: "reading menu.txt; echo HACKED\n"
```

`exec` đưa cả chuỗi cho shell, và shell hiểu dấu `;` là bắt đầu một lệnh mới. Thay `echo HACKED` bằng lệnh xóa dữ liệu thì hậu quả rõ rồi. `execFile` và `spawn` không qua shell, nên tham số chỉ là chữ. Cùng ý với tham số ràng buộc của SQL: tách **lệnh** khỏi **dữ liệu**.

### Giới hạn thời gian

```javascript
import { execFile, spawn } from 'node:child_process';
import { once } from 'node:events';
import { promisify } from 'node:util';

try {
  await promisify(execFile)('sleep', ['30'], { timeout: 50 });
} catch (error) {
  console.log('timeout: killed', error.killed, error.signal);
}

const child = spawn('sleep', ['30'], { signal: AbortSignal.timeout(50) });
const [error] = await once(child, 'error');
console.log('AbortSignal:', error.name);
```

Kết quả của `timeout.mjs`:

```
timeout: killed true SIGTERM
AbortSignal: AbortError
```

### Trao đổi tin nhắn với `fork`

`fork_child.mjs` nhận việc và trả lời:

```javascript
// module: started by fork.mjs
process.on('message', ({ from, to }) => {
  let total = 0;
  for (let n = from; n <= to; n += 1) {
    total += n;
  }
  process.send({ total });
  process.disconnect();
});
```

`fork.mjs`:

```javascript
import { fork } from 'node:child_process';
import { once } from 'node:events';

const child = fork('fork_child.mjs');
child.send({ from: 1, to: 1_000_000 });
const [message] = await once(child, 'message');
console.log(message);
```

```
{ total: 500000500000 }
```

`disconnect()` đóng kênh tin nhắn; quên nó thì tiến trình con còn chờ và không thoát.

## Cùng làm (We Do): nén một file

Gọi `gzip` để nén, giữ file gốc, quá 30 giây thì dừng:

```js
await promisify(____)('gzip', ['--keep', '--force', ____], { ____: 30_000 });
```

với `fileName` là biến do người dùng chọn.

Gợi ý: nếu tên file bắt đầu bằng dấu `-` thì `gzip` hiểu nó là gì?

Đáp án: `execFile`, `'--', fileName`, `timeout`. Dấu `--` báo "từ đây trở đi là tên file, không phải tùy chọn". Không có shell vẫn chưa đủ nếu chương trình hiểu nhầm tham số.

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `linesOf(command, args)`: async generator trả ra từng dòng **trong lúc** lệnh đang chạy. Người dùng `break` giữa chừng thì phải tắt tiến trình con.
2. `runAll(commands, limit)`: chạy nhiều lệnh, tối đa `limit` cái cùng lúc, trả về mã thoát theo thứ tự.

```javascript
// module: solutions for the exercises
import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';

export async function* linesOf(command, args) {
  const child = spawn(command, args, { stdio: ['ignore', 'pipe', 'inherit'] });
  const exit = new Promise((resolve, reject) => {
    child.on('error', reject);
    child.on('close', resolve);
  });
  exit.catch(() => {});
  try {
    yield* createInterface({ input: child.stdout });
    const code = await exit;
    if (code !== 0) {
      throw new Error(`${command} exited with code ${code}`);
    }
  } finally {
    child.kill();
  }
}

export async function runAll(commands, limit) {
  const results = new Array(commands.length);
  let next = 0;
  async function worker() {
    while (next < commands.length) {
      const index = next;
      next += 1;
      const [command, ...args] = commands[index];
      results[index] = await new Promise((resolve) => {
        const child = spawn(command, args, { stdio: 'ignore' });
        child.on('error', (error) => resolve(error.code));
        child.on('close', (code) => resolve(code));
      });
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, commands.length) }, worker));
  return results;
}
```

Test dùng lệnh `yes`, in mãi không dừng: nếu quên tắt, chương trình sẽ treo.

# Lỗi hay gặp

1. **Ghép chuỗi vào `exec`.** Dùng `execFile` hoặc `spawn` với mảng tham số. Tùy chọn `shell: true` cũng mở lại đúng lỗ hổng đó.
2. **Chỉ nghe `stdout`.** Nhiều chương trình như `ffmpeg` viết mọi thứ ra `stderr`. Không cần thì đặt `stdio: ['ignore', 'pipe', 'inherit']`.
3. **Đầu ra lớn với `execFile`.** Vượt giới hạn thì lỗi `ERR_CHILD_PROCESS_STDIO_MAXBUFFER`. Chuyển sang `spawn`.
4. **Không kiểm tra mã thoát.** `spawn` không ném lỗi khi lệnh thất bại. Phải tự xem `code !== 0`.
5. **Để lại tiến trình mồ côi.** Khi chương trình chính tắt, tiến trình con có thể vẫn chạy. Gọi `child.kill()` trong phần tắt êm (bài 016).

# Tóm tắt

- `execFile` cho lệnh ngắn, `spawn` cho luồng dữ liệu, `fork` cho một file Node.js khác.
- Tham số là mảng, không qua shell; thêm `--` trước tên file của người dùng.
- Xử lý cả ba: sự kiện `error`, mã thoát, và `stderr`.
- Luôn có giới hạn thời gian, và tắt tiến trình con khi không cần nữa.

Bài tiếp theo: `019-worker-threads`, chạy song song mà không cần tiến trình mới.
