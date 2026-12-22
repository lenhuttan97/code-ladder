---
title: "npm và package.json"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/001-node-runtime-and-scripts
status: verified
scene3d: null
sources:
  - https://docs.npmjs.com/cli/v11/configuring-npm/package-json
  - https://docs.npmjs.com/about-semantic-versioning  # ^, ~
  - https://docs.npmjs.com/cli/v11/commands/npm-ci
  - https://docs.npmjs.com/cli/v11/commands/npx
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Khởi tạo dự án và giải thích các trường chính của `package.json`.
- Cài, gỡ thư viện; phân biệt `dependencies` và `devDependencies`.
- Đọc `^1.2.3` và nói vì sao cần lockfile.
- Viết npm script và chạy công cụ bằng `npx`.

# Giải thích

Bài 001 chạy một file đơn lẻ. Dự án thật dùng thư viện của người khác. **npm** đi kèm Node.js, tải thư viện từ kho https://www.npmjs.com và ghi lại bạn đã dùng gì.

## 1. `package.json`

`npm init -y` tạo file này. Nó là hồ sơ của dự án:

| Trường | Ý nghĩa |
|---|---|
| `name`, `version` | tên và phiên bản |
| `type` | `"module"` để dùng `import` (bài 003) |
| `scripts` | lệnh tắt của dự án |
| `dependencies` | thư viện cần khi **chạy** |
| `devDependencies` | thư viện chỉ cần khi **phát triển** (kiểm thử, định dạng code) |

## 2. Cài và gỡ

- `npm install dayjs`: tải vào `node_modules/`, ghi vào `dependencies`.
- `npm install --save-dev prettier`: ghi vào `devDependencies`.
- `npm uninstall dayjs`: gỡ cả hai nơi.
- `npm install` không tên: cài mọi thứ ghi trong `package.json`.

## 3. Số phiên bản

`1.4.2` là **major.minor.patch**: thay đổi phá vỡ, tính năng mới, sửa lỗi.

- `^1.4.2`: từ 1.4.2 tới trước 2.0.0. Mặc định khi cài.
- `~1.4.2`: từ 1.4.2 tới trước 1.5.0.
- `1.4.2`: đúng bản đó.

## 4. Lockfile

`^1.4.2` hôm nay và tháng sau có thể ra hai bản khác nhau. `package-lock.json` ghi **chính xác** bản đã cài của mọi thư viện, kể cả thư viện của thư viện. Commit nó cùng `package.json`; không commit `node_modules/`.

Trên CI và máy chủ dùng `npm ci`: xóa `node_modules`, cài đúng theo lockfile, và báo lỗi nếu lockfile lệch với `package.json`.

## 5. Script và `npx`

`"scripts": { "start": "node app.js" }` rồi `npm run start` (`start` và `test` gọi tắt được: `npm start`). Trong script, công cụ cài ở `node_modules` gọi thẳng bằng tên.

`npx prettier .` chạy công cụ của dự án từ dòng lệnh. Chưa cài thì `npx` hỏi rồi tải về; đọc kỹ tên trước khi đồng ý, vì bạn sắp chạy code của người lạ.

# Ví dụ

Mỗi khối dưới đây gõ trong thư mục trống. `bash code/run.sh` kiểm tra phần không cần mạng: npm script và quy tắc phiên bản.

## Ví dụ mẫu (I Do): dựng dự án

```bash
mkdir bill && cd bill
npm init -y
npm pkg set type=module scripts.start="node app.js"
npm install dayjs
npm install --save-dev prettier
```

`package.json` sau đó (rút gọn, số phiên bản tùy lúc cài):

```json
{
  "name": "bill",
  "version": "1.0.0",
  "type": "module",
  "scripts": { "start": "node app.js" },
  "dependencies": { "dayjs": "^1.11.0" },
  "devDependencies": { "prettier": "^3.0.0" }
}
```

Tạo `.gitignore` có dòng `node_modules/`, viết `app.js`, rồi `npm start`.

Vì sao làm thế này?

- `dayjs` cần khi chương trình chạy; `prettier` chỉ để định dạng code. Trên máy chủ, `npm ci --omit=dev` bỏ qua nhóm sau.
- Người khác tải dự án về chỉ cần `npm ci` rồi `npm start`; không phải hỏi bạn chạy file nào.

## Cùng làm (We Do): đọc phiên bản

Yêu cầu: viết `allows(range, version)` cho hai dạng `^` và `~`, để tự kiểm tra hiểu biết ở mục 3 (chỉ với major từ 1 trở lên).

Điền các chỗ trống. Gợi ý: phần nào phải giữ nguyên ở mỗi dạng?

```js
export function allows(range, version) {
  const symbol = range[0];
  const base = parse(range.slice(1));
  const wanted = parse(version);
  if (compare(wanted, base) < 0) return false;
  if (symbol === "^") return ____;
  return ____;
}
```

Đáp án (`we_do_semver.js`):

```js
const parse = (text) => text.split(".").map(Number);

function compare(a, b) {
  for (let i = 0; i < 3; i++) {
    if (a[i] !== b[i]) return a[i] - b[i];
  }
  return 0;
}

function allows(range, version) {
  const symbol = range[0];
  const base = parse(range.slice(1));
  const wanted = parse(version);
  if (compare(wanted, base) < 0) return false;
  if (symbol === "^") return wanted[0] === base[0];
  return wanted[0] === base[0] && wanted[1] === base[1];
}

for (const version of ["1.4.1", "1.4.9", "1.10.0", "2.0.0"]) {
  console.log(version, allows("^1.4.2", version), allows("~1.4.2", version));
}
```

Kết quả:

```text
1.4.1 false false
1.4.9 true true
1.10.0 true false
2.0.0 false false
```

`1.10.0` lớn hơn `1.4.2` vì so từng **số**, không so chuỗi. Trong dự án thật dùng thư viện `semver`; với `0.x`, `^` chặt hơn.

## Tự làm (You Do)

1. Trong `code/` có `package.json` với ba script. Viết thêm script `check` chạy lần lượt `hello` rồi `bye` bằng `&&`. Lời giải nằm trong file; `run.sh` kiểm tra `npm run check` in `xin chào` rồi `tạm biệt`.
2. Trong một dự án thật, `npm ls` và `npm outdated` cho biết gì?
3. Xóa `node_modules` rồi chạy `npm ci`. Vì sao mọi thứ trở lại y như cũ?

# Lỗi hay gặp

## 1. Dùng thư viện chưa cài

Sai (`broken_missing_package.js`):

```js
import dayjs from "dayjs-chua-cai";
console.log(dayjs());
```

Lỗi thật:

```text
Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'dayjs-chua-cai'
```

Vì sao: không có trong `node_modules`: chưa cài, gõ sai tên, hoặc vừa tải dự án về mà quên `npm install`. Cách sửa: `npm install <tên>`; kiểm tra chính tả trên npmjs.com, vì có gói độc hại cố tình đặt tên gần giống.

## 2. Đưa `node_modules` lên Git

Repo phình ra hàng trăm MB. Cách sửa: thêm vào `.gitignore`, rồi `git rm -r --cached node_modules` (bài `git/core#007`).

## 3. Xóa lockfile khi gặp lỗi cài đặt

Lỗi có thể biến mất, nhưng mọi thư viện nhảy sang bản khác cùng lúc. Cách sửa: đọc thông báo; xung đột lockfile khi gộp nhánh thì chạy `npm install` để npm tự sửa.

# Tóm tắt

- `package.json` ghi điều mong muốn, `package-lock.json` ghi bản chính xác; commit cả hai.
- `dependencies` để chạy, `devDependencies` để phát triển.
- `^` giữ major, `~` giữ cả minor.
- `npm install` khi phát triển, `npm ci` trên CI; script gom lệnh vào một chỗ.

Bài tiếp theo: `003-commonjs-vs-esm` — chia chương trình thành nhiều file.
