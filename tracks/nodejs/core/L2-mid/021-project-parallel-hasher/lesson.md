---
title: "Mini-project: băm cả thư mục bằng nhiều luồng"
track: nodejs/core
level: L2
prereqs:
  - tracks/nodejs/core/L2-mid/018-child-processes
  - tracks/nodejs/core/L2-mid/019-worker-threads
  - tracks/nodejs/core/L2-mid/020-cluster-pm2
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/worker_threads.html
  - https://nodejs.org/docs/latest-v22.x/api/crypto.html#class-hash
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tính SHA-256 của file lớn bằng stream, không nạp cả file vào RAM.
2. Chia file cho nhiều worker sao cho chúng bận đều nhau.
3. Chứng minh bản song song cho **cùng** kết quả với bản tuần tự, và đo xem nhanh hơn bao nhiêu.
4. Xử lý file không đọc được mà không mất kết quả của file khác.

# Giải thích

Dự án này ghép stream (009), worker (019) và test (015).

**Hàm băm** biến dữ liệu dài bất kỳ thành một chuỗi ngắn cố định. Đổi một bit thì chuỗi khác hẳn. Nhờ vậy ta kiểm tra được bản sao lưu có nguyên vẹn không, và tìm được các file trùng nội dung dù khác tên.

Yêu cầu:

1. Băm mọi file trong thư mục, gồm cả thư mục con.
2. Dùng nhiều luồng; kết quả theo thứ tự tên file.
3. File lỗi thì ghi nhận lỗi, không dừng cả chương trình.
4. Xuất danh sách mà lệnh `sha256sum --check` đọc được.

## Có thật là cần nhiều luồng không?

Băm vừa **đọc đĩa** (chờ) vừa **tính toán** (CPU). Với SSD, phần tính toán chiếm phần lớn thời gian, nên nhiều luồng có lợi. Với đĩa quay hoặc ổ mạng, đĩa là chỗ nghẽn, và nhiều luồng có thể còn chậm hơn. Vì vậy phải **đo**, không đoán.

## Việc lớn làm trước

Có một file 10 GB và một trăm file nhỏ. Nếu file lớn được lấy ra sau cùng, mọi luồng khác ngồi chờ nó. Lấy file lớn nhất trước thì cuối cùng chỉ còn file nhỏ để lấp chỗ trống.

# Ví dụ

## Ví dụ mẫu (I Do)

### Băm một file

`hash_file.mjs`, dùng chung cho cả hai bản:

```javascript
// module: shared by the worker and the sequential version
import { createHash } from 'node:crypto';
import { createReadStream } from 'node:fs';
import { pipeline } from 'node:stream/promises';

export async function hashFile(path) {
  const hash = createHash('sha256');
  await pipeline(createReadStream(path), hash);
  return hash.digest('hex');
}
```

Đối tượng `hash` là một stream ghi được, nên `pipeline` nối thẳng vào. File 10 GB cũng chỉ tốn vài chục KB bộ nhớ mỗi lúc.

### Worker

`hash_worker.mjs`:

```javascript
// module: worker entry
import { parentPort } from 'node:worker_threads';
import { hashFile } from './hash_file.mjs';

parentPort.on('message', async ({ index, path }) => {
  try {
    parentPort.postMessage({ index, digest: await hashFile(path) });
  } catch (error) {
    parentPort.postMessage({ index, error: error.code ?? error.message });
  }
});
```

Lỗi được gửi về như một **kết quả**. Nếu để nó thành lỗi không bắt, worker sẽ chết, như đã thấy ở bài 019.

### Điều phối

`hasher.mjs`:

```javascript
// module: the library
import { readdir, stat } from 'node:fs/promises';
import { availableParallelism } from 'node:os';
import { join, relative, sep } from 'node:path';
import { Worker } from 'node:worker_threads';
import { hashFile } from './hash_file.mjs';

export async function listFiles(folder) {
  const entries = await readdir(folder, { recursive: true, withFileTypes: true });
  return entries.filter((entry) => entry.isFile()).map((entry) => join(entry.parentPath, entry.name)).sort();
}

export async function hashSequentially(paths) {
  const results = [];
  for (const path of paths) {
    results.push(await hashFile(path).then((digest) => ({ path, digest }), (error) => ({ path, error: error.code })));
  }
  return results;
}

export async function hashInParallel(paths, size = availableParallelism()) {
  const sizes = await Promise.all(paths.map((path) => stat(path).then((info) => info.size, () => 0)));
  const largestFirst = paths.map((path, index) => index).sort((a, b) => sizes[b] - sizes[a]);
  const results = paths.map((path) => ({ path }));

  await Promise.all(Array.from({ length: Math.min(size, paths.length) }, () => new Promise((resolve, reject) => {
    const worker = new Worker(new URL('./hash_worker.mjs', import.meta.url));
    const giveWork = () => {
      if (largestFirst.length === 0) {
        worker.terminate().then(resolve);
        return;
      }
      const index = largestFirst.shift();
      worker.postMessage({ index, path: paths[index] });
    };
    worker.on('message', ({ index, ...outcome }) => {
      Object.assign(results[index], outcome);
      giveWork();
    });
    worker.on('error', reject);
    giveWork();
  })));
  return results;
}

export function findDuplicates(results) {
  const groups = Map.groupBy(results.filter((result) => result.digest), (result) => result.digest);
  return [...groups.values()].filter((group) => group.length > 1).map((group) => group.map((result) => result.path));
}

/** One line per file, in the format that `sha256sum --check` understands. */
export const formatManifest = (folder, results) =>
  results.filter(({ digest }) => digest)
    .map(({ path, digest }) => `${digest}  ${relative(folder, path).split(sep).join('/')}\n`).join('');
```

- Mỗi worker xong một file thì xin file tiếp. Không chia sẵn, nên luồng nhanh tự làm nhiều hơn.
- Kết quả ghi vào `results[index]`, nên thứ tự luôn theo đầu vào.
- Chỉ gửi **đường dẫn** cho worker, không gửi nội dung file.
- Hết việc thì `terminate()`, và Promise của worker đó hoàn thành.

### Đo

`demo.mjs` tạo 12 file, mỗi file 24 MB, trong đó có một cặp trùng nội dung:

```javascript
import { mkdtemp, rm, writeFile } from 'node:fs/promises';
import { availableParallelism, tmpdir } from 'node:os';
import { basename, join } from 'node:path';
import { findDuplicates, hashInParallel, hashSequentially, listFiles } from './hasher.mjs';

const folder = await mkdtemp(join(tmpdir(), 'hash-'));
try {
  const megabyte = 1024 * 1024;
  for (let i = 0; i < 12; i += 1) {
    await writeFile(join(folder, `file-${String(i).padStart(2, '0')}.bin`), Buffer.alloc(24 * megabyte, i % 11));
  }
  const paths = await listFiles(folder);

  const timed = async (run) => {
    const start = performance.now();
    return [await run(), performance.now() - start];
  };
  const [oneByOne, slow] = await timed(() => hashSequentially(paths));
  const [together, fast] = await timed(() => hashInParallel(paths, Math.min(4, availableParallelism())));

  console.log('files:', paths.length, '| same digests:', JSON.stringify(oneByOne) === JSON.stringify(together));
  console.log('duplicates:', findDuplicates(together).map((group) => group.map((path) => basename(path))));
  console.error(`sequential ${slow.toFixed(0)} ms, 4 workers ${fast.toFixed(0)} ms`);
} finally {
  await rm(folder, { recursive: true });
}
```

```
files: 12 | same digests: true
duplicates: [ [ 'file-00.bin', 'file-11.bin' ] ]
```

Thời gian được in riêng ra `stderr`. Chạy 9 lần trên máy viết bài và lấy lần nhanh nhất của mỗi bản (số của bạn sẽ khác):

```
sequential 252 ms, 4 workers 125 ms
```

Phải chạy nhiều lần vì các chương trình khác trên máy làm số đo dao động: có lần bản tuần tự mất hơn 1700 ms.

Nhanh gấp đôi, không phải gấp bốn: khởi động worker tốn thời gian, và các luồng cùng tranh bộ nhớ. File vừa ghi xong còn nằm trong bộ đệm của hệ điều hành, nên phép đo này chưa tính thời gian đọc đĩa thật.

## Cùng làm (We Do): so hai bản sao lưu

Có danh sách băm của tuần trước và tuần này. Tìm file bị đổi, bị thêm, bị xóa:

```js
const before = new Map(oldResults.map(({ path, digest }) => [path, digest]));
const after = new Map(newResults.map(({ path, digest }) => [path, digest]));

const added = [...after.keys()].filter((path) => ____);
const removed = [...before.keys()].filter((path) => ____);
const changed = [...after].filter(([path, digest]) => before.has(path) && ____);
```

Gợi ý: file mới có mặt trong `before` không?

Đáp án: `!before.has(path)`; `!after.has(path)`; `before.get(path) !== digest`.

## Tự làm (You Do)

1. Viết lệnh `node cli.mjs <thư mục>` in danh sách băm, và thoát với mã 1 nếu có file lỗi.
2. In tiến độ `35/120` ra `stderr`. Vì sao không in ra `stdout`?
3. Chạy với 1, 2, 4, 8 worker trên một thư mục lớn của bạn và vẽ bảng thời gian.
4. Thêm test: hai file cùng kích thước nhưng khác nội dung không bị coi là trùng.

Bài 2: người dùng sẽ chuyển `stdout` vào file (`> checksums.txt`); tiến độ lẫn vào đó sẽ làm hỏng danh sách.

Test của dự án (`hasher.test.mjs`):

```javascript
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { after, before, test } from 'node:test';
import { findDuplicates, formatManifest, hashInParallel, hashSequentially, listFiles } from './hasher.mjs';

let folder;
const sha256 = (text) => createHash('sha256').update(text).digest('hex');

before(() => {
  folder = mkdtempSync(join(tmpdir(), 'hasher-'));
  mkdirSync(join(folder, 'sub'));
  writeFileSync(join(folder, 'a.txt'), 'trà');
  writeFileSync(join(folder, 'empty.txt'), '');
  writeFileSync(join(folder, 'sub', 'b.txt'), 'trà');
});
after(() => rmSync(folder, { recursive: true }));

test('hashes nested files and keeps the input order', async () => {
  const paths = await listFiles(folder);
  const expected = [sha256('trà'), sha256(''), sha256('trà')];
  assert.deepEqual((await hashInParallel(paths, 2)).map((r) => r.digest), expected);
  assert.deepEqual(await hashInParallel(paths, 8), await hashSequentially(paths));
});

test('one unreadable file does not stop the others', async () => {
  const [missing, good] = await hashInParallel([join(folder, 'nope'), join(folder, 'a.txt')], 1);
  assert.equal(missing.error, 'ENOENT');
  assert.equal(good.digest, sha256('trà'));
});

test('finds duplicates', async () => {
  const groups = findDuplicates(await hashInParallel(await listFiles(folder)));
  assert.deepEqual(groups, [[join(folder, 'a.txt'), join(folder, 'sub', 'b.txt')]]);
});

test('no files', async () => {
  assert.deepEqual(await hashInParallel([]), []);
});

test('sha256sum accepts the manifest', async () => {
  const manifest = formatManifest(folder, await hashInParallel(await listFiles(folder)));
  const output = execFileSync('sha256sum', ['--check', '-'], { cwd: folder, input: manifest, encoding: 'utf8' });
  assert.equal(output.match(/: OK/g).length, 3);
});
```

Test cuối nhờ một chương trình **khác**, `sha256sum`, xác nhận kết quả. Kiểm tra chéo như vậy bắt được cả lỗi mà cả hai bản của ta cùng mắc.

# Lỗi hay gặp

1. **`readFile` rồi mới băm.** Tám worker, mỗi cái nạp một file 2 GB, là 16 GB RAM. Dùng stream.
2. **Chia sẵn "mỗi worker N file".** Một worker nhận toàn file lớn và mọi người chờ nó. Cho worker tự xin việc.
3. **Gom kết quả bằng `push`.** Thứ tự thay đổi mỗi lần chạy, nên không so được hai lần.
4. **Kết luận "song song nhanh hơn" sau một lần đo trên file nhỏ.** Với vài file nhỏ, khởi động worker tốn hơn cả việc băm. Đo với dữ liệu giống thật, vài lần.
5. **Dùng SHA-256 để lưu mật khẩu.** Nó quá nhanh, nên kẻ tấn công thử được hàng tỷ mật khẩu. Mật khẩu cần hàm chậm có chủ đích như Argon2 hay scrypt.

# Tóm tắt

- Băm bằng stream để bộ nhớ không phụ thuộc kích thước file.
- Worker tự xin việc, việc lớn làm trước.
- Lỗi của một file là một kết quả, không phải sự cố.
- So với bản tuần tự để biết đúng, đo để biết nhanh hơn.

Bài tiếp theo: `022-event-loop-libuv` (bậc L3), bên trong vòng lặp sự kiện của Node.js.
