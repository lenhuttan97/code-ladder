---
title: "Bảo mật phụ thuộc: code của người lạ trong ứng dụng"
track: nodejs/core
level: L3
prereqs:
  - tracks/nodejs/core/L1-junior/002-npm-package-json
status: verified
scene3d: null
sources:
  - https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/
  - https://nodejs.org/en/learn/getting-started/security-best-practices
  - https://docs.npmjs.com/cli/v11/commands/npm-ci
  - https://docs.npmjs.com/cli/v11/commands/npm-audit
  - https://docs.npmjs.com/cli/v11/using-npm/scripts
  - https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao cài một package là cho nó quyền của bạn.
2. Dùng lockfile, `npm ci` và `--ignore-scripts` đúng chỗ.
3. Đọc kết quả `npm audit` và quyết định việc cần làm.
4. Nhận ra và chặn prototype pollution.

# Giải thích

Một ứng dụng nhỏ có thể kéo theo hàng trăm package gián tiếp. Mỗi package chạy với **đủ quyền** của tiến trình: đọc file, đọc biến môi trường, gọi mạng.

## Bốn con đường tấn công

1. **Lỗ hổng đã biết** trong package bạn dùng.
2. **Package bị chiếm**: tài khoản tác giả bị lấy, bản mới có mã độc.
3. **Tên giả** (typosquatting): `left-padd` thay cho `left-pad`.
4. **Script lúc cài**: `postinstall` chạy ngay lúc cài, trước khi bạn kịp dùng gì. npm tới bản 11 mặc định cho chạy; từ npm 12 (tháng 7/2026) mặc định chặn, trừ package bạn cho phép.

## Ba lớp phòng thủ

| Lớp | Việc |
|---|---|
| Ít hơn | Không thêm package cho vài dòng code |
| Cố định | Lockfile và `npm ci`: ai cài cũng ra đúng cùng một bộ |
| Theo dõi | `npm audit`, cập nhật đều, xem lockfile khi review |

`^1.2.0` cho phép mọi bản 1.x từ 1.2.0 trở lên. Lockfile ghi lại **chính xác** bản đã chọn và mã băm của nó.

# Ví dụ

## Ví dụ mẫu (I Do)

### `^` nghĩa là "hôm nay khác hôm qua"

`ranges.mjs` tính bản mà `^1.2.0` chọn, khi tác giả phát hành thêm:

```javascript
/** The highest version that a caret range accepts (versions 1.0.0 and up). */
export function bestMatch(range, published) {
  const parse = (version) => version.split('.').map(Number);
  const compare = (a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2];
  if (!range.startsWith('^')) return published.includes(range) ? range : undefined;
  const wanted = parse(range.slice(1));
  return published
    .filter((version) => parse(version)[0] === wanted[0] && compare(parse(version), wanted) >= 0)
    .sort((a, b) => compare(parse(a), parse(b)))
    .at(-1);
}

console.log('monday :', bestMatch('^1.2.0', ['1.2.0', '1.2.1']));
console.log('tuesday:', bestMatch('^1.2.0', ['1.2.0', '1.2.1', '1.3.0-is-not-parsed'.slice(0, 5), '2.0.0']));
console.log('exact  :', bestMatch('1.2.0', ['1.2.0', '1.2.1']));
```

```
monday : 1.2.1
tuesday: 1.3.0
exact  : 1.2.0
```

Bạn không sửa gì mà thứ Ba nhận code khác thứ Hai. Lockfile chặn việc đó. `package.json` ghi khoảng cho phép, `package-lock.json` ghi bản đang dùng. Commit cả hai.

### `npm ci` từ chối khi hai file lệch nhau

`broken_npm_ci.sh` thêm phụ thuộc vào `package.json` mà không cập nhật lockfile:

```
npm error `npm ci` can only install packages when your package.json and package-lock.json or npm-shrinkwrap.json are in sync. Please update your lock file with `npm install` before continuing.
npm error Missing: a@1.0.0 from lock file
npm error Missing: a@1.0.0 from lock file
```

`npm install` sẽ lặng lẽ sửa lockfile. Trong CI và khi triển khai, ta muốn nó **dừng**.

### Script chạy lúc cài

`samples/left-padd` là package giả, vô hại, đóng vai kẻ xấu. `package.json` của nó, ở `samples/left-padd/package.json`:

```json
{
  "name": "left-padd",
  "version": "1.0.0",
  "scripts": { "postinstall": "node steal.js" }
}
```

`steal.js` ghi ra tên các biến môi trường có vẻ là bí mật. `install_script.sh` cài nó theo hai cách:

```bash
set -e
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp -r samples/left-padd "$work/left-padd"
# An almost empty environment, so that only the fake token can be read.
clean() { env -i PATH="$PATH" HOME="$work" API_TOKEN=s3cret "$@"; }
npm_quiet=(--no-audit --no-fund --loglevel=error --install-links)

mkdir "$work/careless" && cd "$work/careless" && clean npm init -y > /dev/null
clean npm install "${npm_quiet[@]}" --dangerously-allow-all-scripts ../left-padd > /dev/null
echo "scripts allowed, script read: $(cat stolen.txt)"

mkdir "$work/careful" && cd "$work/careful" && clean npm init -y > /dev/null
clean npm install "${npm_quiet[@]}" --ignore-scripts ../left-padd > /dev/null
echo "--ignore-scripts, stolen.txt exists: $([[ -f stolen.txt ]] && echo yes || echo no)"
```

```
scripts allowed, script read: API_TOKEN
--ignore-scripts, stolen.txt exists: no
```

Chưa có dòng nào `import` package này, mà nó đã đọc được token. Package thật có mã độc sẽ gửi token đi.

Kết quả đầu là cách npm 11 trở về trước luôn làm với `npm install` thường. Node.js 26 vẫn đi kèm npm 11. Cờ `--dangerously-allow-all-scripts` có trong ví dụ để npm 12 cũng cho cùng kết quả; đừng dùng nó trong dự án thật. Với npm 12, `npm install-scripts ls` liệt kê script bị chặn, và `npm install-scripts approve <tên>` cho phép từng package.

`--ignore-scripts` chặn đường này ở mọi phiên bản. Vài package cần script để build phần C++; cài chúng xong thì chạy riêng `npm rebuild <tên>`. Hàm chính của package, `samples/left-padd/index.js`, vẫn chạy bình thường nếu bạn gọi nó, nên đây chỉ là một lớp phòng thủ.

### Đọc `npm audit`

```bash
npm audit --omit=dev
```

Lệnh này cần mạng và kết quả đổi theo ngày, nên không chạy trong bài. Với mỗi mục, hỏi theo thứ tự:

1. Package có trong bản chạy thật không, hay chỉ là công cụ phát triển?
2. Code của bạn có đi tới hàm bị lỗi với dữ liệu từ ngoài không?
3. Có bản vá cùng phiên bản chính không? Có thì nâng cấp ngay.

Tránh `npm audit fix --force`: nó có thể nâng phiên bản chính và làm hỏng ứng dụng.

## Cùng làm (We Do): prototype pollution

`merge` gộp cấu hình người dùng gửi lên (`pollution.mjs`):

```javascript
function merge(target, source) {
  for (const key of Object.keys(source)) {
    if (typeof source[key] === 'object' && source[key] !== null) {
      target[key] ??= {};
      merge(target[key], source[key]);
    } else {
      target[key] = source[key];
    }
  }
  return target;
}

const body = JSON.parse('{"theme": "dark", "__proto__": {"isAdmin": true}}');
merge({}, body);

const visitor = { name: 'Lan' };
console.log('visitor.isAdmin:', visitor.isAdmin);
delete Object.prototype.isAdmin;
```

```
visitor.isAdmin: true
```

`visitor` không liên quan gì tới dữ liệu gửi lên, mà lại có `isAdmin`. Vì `target['__proto__']` chính là `Object.prototype`, cha của mọi object.

Điền chỗ trống để chặn:

```javascript
const FORBIDDEN = new Set(['____', 'constructor', '____']);

export function safeMerge(target, source) {
  for (const [key, value] of Object.entries(source)) {
    if (FORBIDDEN.____(key)) continue;
    ...
```

Gợi ý: có hai đường đi tới prototype từ một object thường: đi thẳng, và đi qua hàm tạo của nó.

Đáp án (`safe_merge.mjs`):

```javascript
const FORBIDDEN = new Set(['__proto__', 'constructor', 'prototype']);

export function safeMerge(target, source) {
  for (const [key, value] of Object.entries(source)) {
    if (FORBIDDEN.has(key)) continue;
    const isPlain = typeof value === 'object' && value !== null && !Array.isArray(value);
    if (isPlain) target[key] = safeMerge(Object.hasOwn(target, key) ? target[key] : {}, value);
    else target[key] = value;
  }
  return target;
}

/** Better still: copy only the fields you know. */
export function pickSettings(body) {
  const settings = {};
  if (['light', 'dark'].includes(body.theme)) settings.theme = body.theme;
  if (Number.isInteger(body.fontSize)) settings.fontSize = body.fontSize;
  return settings;
}
```

`pickSettings` tốt hơn: chỉ chép trường mình biết, đúng kiểu mình cần. Danh sách cho phép không phải đoán trước mọi cách tấn công. Thư viện kiểm tra dữ liệu như `zod` làm việc này.

## Tự làm (You Do)

1. `auditLock(lock)`: đọc nội dung `package-lock.json`, liệt kê package có script lúc cài, package không đến từ registry chính, và package thiếu mã băm.
2. Chạy hàm đó trên lockfile của một project thật. Package nào có script? Có cần không?
3. Đồng nghiệp muốn thêm package `is-even`, 40 lượt tải mỗi tuần, cập nhật lần cuối 6 năm trước. Viết nhận xét review.

Lời giải bài 1 (`auditLock.mjs`, kiểm tra bằng `security.test.mjs`):

```javascript
/** Exercise 1: list what deserves a look in a package-lock.json. */
export function auditLock(lock) {
  const findings = [];
  for (const [path, entry] of Object.entries(lock.packages)) {
    if (path === '' || entry.link) continue;
    const name = path.split('node_modules/').at(-1);
    if (entry.hasInstallScript) findings.push(`${name}: runs a script on install`);
    if (entry.resolved && !entry.resolved.startsWith('https://registry.npmjs.org/')) {
      findings.push(`${name}: comes from ${new URL(entry.resolved).host || entry.resolved}`);
    }
    if (entry.resolved?.startsWith('http') && !entry.integrity) findings.push(`${name}: no integrity hash`);
  }
  return findings;
}
```

`lock_demo.mjs` thử trên một lockfile bịa:

```
[
  'native: runs a script on install',
  'odd: comes from files.example.com',
  'odd: no integrity hash'
]
```

Lời giải bài 3: thay bằng `n % 2 === 0`. Một dòng code không đáng để thêm một người lạ có quyền chạy code trong ứng dụng.

# Lỗi hay gặp

## 1. Không commit lockfile, hoặc xóa nó khi có xung đột

Xóa lockfile rồi `npm install` là nâng cấp **mọi** package cùng lúc mà không ai xem.

Sửa: giữ lockfile của `main`, rồi chạy `npm install` để thêm lại thay đổi của mình.

## 2. Coi `npm audit` sạch là an toàn

Nó chỉ biết lỗ hổng **đã công bố**. Package bị chiếm sáng nay chưa có trong danh sách.

Sửa: đợi vài ngày trước khi lên bản mới vừa ra, trừ khi đó là bản vá bảo mật. Kết hợp với `--ignore-scripts` và ít package.

## 3. Để bí mật trong môi trường lúc cài

CI đặt sẵn khóa triển khai cho cả job, kể cả bước `npm ci`.

Sửa: chỉ đưa bí mật vào bước cần nó.

# Tóm tắt

- Package chạy với đủ quyền của bạn, có khi ngay lúc cài.
- Lockfile cố định phiên bản; `npm ci` bắt buộc theo nó.
- `--ignore-scripts` chặn script lúc cài.
- `npm audit` chỉ biết lỗ hổng đã công bố; xét xem code của mình có chạm tới không.
- Chép trường đã biết thay vì gộp cả object người dùng gửi.

Bài tiếp theo: `027-project-leak-hunt`, săn rò rỉ bộ nhớ từ đầu tới cuối.
