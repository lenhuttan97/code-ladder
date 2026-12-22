---
title: "Mini-project: sắp xếp thư mục"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/004-fs-path
  - tracks/nodejs/core/L1-junior/005-process-env-config
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/manipulating-files/working-with-folders-in-nodejs
  - https://nodejs.org/docs/latest/api/fs.html#fspromisesrenameoldpath-newpath
  - https://nodejs.org/docs/latest/api/util.html#utilparseargsconfig
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết công cụ dòng lệnh nhận đường dẫn và tùy chọn.
- Tách bước **lên kế hoạch** khỏi bước **thực hiện**, để xem trước được.
- Dời file mà không ghi đè file đã có.
- Đổi quy tắc phân loại qua biến môi trường.

# Giải thích

Thư mục Downloads có đủ thứ. Công cụ này chia file vào `images/`, `documents/`, `others/` theo đuôi. Bài ghép 001–005.

## 1. Kế hoạch trước, làm sau

Chương trình động vào file thật nên phải cẩn thận. Chia hai hàm:

- `planMoves(names, rules)`: nhận **tên**, trả về danh sách "dời cái gì vào đâu". Không chạm vào ổ đĩa, nên kiểm tra dễ.
- `applyMoves(folder, moves)`: thực hiện.

Mặc định chỉ **in kế hoạch**. Có `--apply` mới dời thật. Nhiều công cụ gọi chế độ xem trước là *dry run*.

## 2. Không ghi đè

`rename(a, b)` đè lên `b` nếu `b` đã có, không hỏi. Trước khi dời phải kiểm tra, có rồi thì bỏ qua và báo.

## 3. Quy tắc nằm ngoài code

Biến `ORGANIZE_IMAGES=".jpg,.png,.webp"` cho phép đổi danh sách đuôi ảnh mà không sửa code.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy trong thư mục tạm.

## Ví dụ mẫu (I Do), bước 1: phần lõi

File `organizer.js`:

```js
import { access, mkdir, readdir, rename } from "node:fs/promises";
import { extname, join } from "node:path";

export function loadRules(env) {
  const list = (text) => text.split(",").map((item) => item.trim().toLowerCase());
  return {
    images: list(env.ORGANIZE_IMAGES ?? ".jpg,.png"),
    documents: list(env.ORGANIZE_DOCUMENTS ?? ".pdf,.txt"),
  };
}

export function planMoves(names, rules) {
  return names.map((name) => {
    const extension = extname(name).toLowerCase();
    const match = Object.entries(rules).find(([, extensions]) => extensions.includes(extension));
    return { name, to: match ? match[0] : "others" };
  });
}

export async function listFiles(folder) {
  const entries = await readdir(folder, { withFileTypes: true });
  return entries
    .filter((entry) => entry.isFile() && !entry.name.startsWith("."))
    .map((entry) => entry.name)
    .sort();
}

async function exists(path) {
  try {
    await access(path);
    return true;
  } catch {
    return false;
  }
}

export async function applyMoves(folder, moves) {
  const skipped = [];
  for (const { name, to } of moves) {
    const target = join(folder, to, name);
    if (await exists(target)) {
      skipped.push(name);
      continue;
    }
    await mkdir(join(folder, to), { recursive: true });
    await rename(join(folder, name), target);
  }
  return skipped;
}
```

Vì sao viết thế này?

- `planMoves` chỉ nhận mảng tên: thử được bằng một dòng, không cần tạo file.
- `extname(...).toLowerCase()`: máy ảnh hay ghi `.JPG`.
- `withFileTypes: true` cho biết mục nào là thư mục. Thiếu bước lọc, chạy lần hai sẽ dời cả `images/` vào `others/`.
- Bỏ qua file bắt đầu bằng dấu chấm, như `.env`.
- Thứ tự: có đích chưa → tạo thư mục → dời.

## Bước 2: dòng lệnh

File `organize.js`:

```js
import { parseArgs } from "node:util";
import { applyMoves, listFiles, loadRules, planMoves } from "./organizer.js";

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: { apply: { type: "boolean", default: false } },
});

const [folder] = positionals;
if (!folder) {
  console.error("Cách dùng: node organize.js <thư mục> [--apply]");
  process.exitCode = 1;
} else {
  const moves = planMoves(await listFiles(folder), loadRules(process.env));
  for (const { name, to } of moves) {
    console.log(`${name} -> ${to}/`);
  }
  if (values.apply) {
    const skipped = await applyMoves(folder, moves);
    console.log(`Đã dời ${moves.length - skipped.length} file, bỏ qua ${skipped.length}`);
  } else {
    console.log("Mới là xem trước. Thêm --apply để dời thật.");
  }
}
```

Chạy `node organize.js downloads`, với thư mục mẫu `downloads/`:

```text
Photo.JPG -> images/
bill.pdf -> documents/
toys.zip -> others/
Mới là xem trước. Thêm --apply để dời thật.
```

`parseArgs` tách tùy chọn khỏi đường dẫn và báo lỗi khi gõ tùy chọn lạ như `--aply`. Với công cụ dời file, gõ sai mà vẫn chạy thì rất nguy hiểm.

## Cùng làm (We Do): kiểm tra dời thật, `we_do_check.js`

Yêu cầu: dời thật, rồi chạy lại lần hai với một file trùng tên. File trùng phải còn nguyên ở chỗ cũ.

Điền các chỗ trống. Gợi ý: `Promise` nào cũng phải chờ.

```js
async function organize(folder) {
  const moves = planMoves(____ listFiles(folder), loadRules({}));
  return ____;
}

console.log("Bỏ qua:", await organize("box"));
await writeFile(join("box", "a.txt"), "bản mới");
console.log("Bỏ qua:", await organize("box"));
console.log(await readFile(join("box", ____, "a.txt"), "utf8"));
```

Đáp án (`we_do_check.js`):

```js
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { applyMoves, listFiles, loadRules, planMoves } from "./organizer.js";

async function organize(folder) {
  const moves = planMoves(await listFiles(folder), loadRules({}));
  return await applyMoves(folder, moves);
}

await mkdir("box", { recursive: true });
await writeFile(join("box", "a.txt"), "bản cũ");
console.log("Bỏ qua:", await organize("box"));

await writeFile(join("box", "a.txt"), "bản mới");
console.log("Bỏ qua:", await organize("box"));
console.log(await readFile(join("box", "documents", "a.txt"), "utf8"));
console.log(await listFiles("box"));
```

Kết quả:

```text
Bỏ qua: []
Bỏ qua: [ 'a.txt' ]
bản cũ
[ 'a.txt' ]
```

Bản cũ trong `documents/` không bị đè, bản mới còn ở ngoài để bạn tự quyết.

## Tự làm (You Do)

1. **`you_do_1_rules.js`** — kiểm tra `ORGANIZE_IMAGES=".webp"`: `planMoves` với `["a.webp", "b.png"]`. Kết quả: `images others`.
2. **`you_do_2_summary.js`** — viết `summarize(moves)` đếm file theo thư mục đích. Với `["a.jpg", "b.png", "c.zip"]`. Kết quả: `{ images: 2, others: 1 }`.
3. Thêm tùy chọn `--by-month` chia theo tháng sửa file (`stat(path).mtime`). Phần nào của code giữ nguyên?

# Lỗi hay gặp

## 1. Vòng lặp không chờ

`moves.forEach(async (move) => { await rename(...) })` rồi in "Xong": chữ "Xong" hiện trước khi dời xong, và lỗi bên trong không ai bắt. Cách sửa: `for...of` với `await`.

## 2. Thử lần đầu trên dữ liệu thật

Quy tắc sai một chữ là phải nhặt lại hàng trăm file. Cách sửa: chế độ xem trước, và thử trên thư mục mẫu.

## 3. Kiểm tra rồi mới làm có khe hở

Giữa `exists` và `rename`, chương trình khác có thể tạo đúng file đó. Với công cụ cá nhân thì chấp nhận được; chương trình nhiều người dùng cùng lúc thì cần cách chắc hơn. Nên biết giới hạn này và ghi lại.

# Tóm tắt

- Tính kế hoạch bằng hàm thuần, thực hiện bằng hàm riêng.
- Mặc định xem trước; `--apply` mới động vào file.
- Kiểm tra đích trước khi `rename`; bỏ qua thư mục và file ẩn.
- `parseArgs` cho tùy chọn, biến môi trường cho quy tắc.

Bài tiếp theo: `007-events-emitter` — phản ứng khi có chuyện xảy ra.
