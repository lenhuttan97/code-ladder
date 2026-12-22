---
title: "Biến môi trường và cấu hình"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/002-npm-package-json
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/process.html#processenv
  - https://nodejs.org/docs/latest/api/cli.html#--env-fileconfig  # --env-file, --env-file-if-exists
  - https://12factor.net/config  # cấu hình tách khỏi code
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đọc biến môi trường qua `process.env`.
- Nạp file `.env` bằng `node --env-file`, không cần thư viện.
- Gom cấu hình vào một module, kiểm tra và đổi kiểu ngay lúc khởi động.
- Nói được thứ gì là bí mật và để nó ở đâu.

# Giải thích

Chương trình chạy trên máy bạn dùng cổng 3000 và cơ sở dữ liệu thử; trên máy chủ dùng cổng 8080 và cơ sở dữ liệu thật. Code giống nhau, **cấu hình** khác nhau. Ghi thẳng vào code thì mỗi nơi một bản code, và mật khẩu nằm trong Git.

## 1. Biến môi trường

Hệ điều hành cho mỗi chương trình một bảng `tên=giá trị`. Đặt khi chạy:

```bash
PORT=8080 node app.js
```

Đọc bằng `process.env.PORT`. Hai điều phải nhớ: giá trị luôn là **chuỗi**, và biến không có thì là `undefined`.

## 2. File `.env`

Khi phát triển, gõ mười biến mỗi lần chạy thì mệt. Ghi vào file `.env`:

```
PORT=4000
DATABASE_URL=postgres://localhost/shop
```

rồi `node --env-file=.env app.js`. Biến đã đặt sẵn từ bên ngoài **thắng** giá trị trong file. File không có thì Node.js dừng với lỗi; dùng `--env-file-if-exists` nếu thiếu là chuyện bình thường.

`.env` có bí mật nên phải nằm trong `.gitignore`; commit `.env.example` chỉ có tên biến. Trên máy chủ, biến do nền tảng triển khai cấp.

## 3. Một chỗ đọc cấu hình

Rải `process.env.X` khắp nơi thì thiếu một biến, chương trình vẫn khởi động rồi hỏng lúc khách đang dùng. Hãy đọc **một lần** trong `config.js`: kiểm tra đủ, đổi kiểu, rồi xuất một object. Thiếu thì dừng ngay lúc khởi động, kèm tên biến còn thiếu.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `config.js`

```js
export function loadConfig(env) {
  const missing = ["DATABASE_URL", "API_KEY"].filter((name) => !env[name]);
  if (missing.length > 0) {
    throw new Error(`Thiếu biến môi trường: ${missing.join(", ")}`);
  }

  const port = Number(env.PORT ?? 3000);
  if (!Number.isInteger(port) || port < 1 || port > 65535) {
    throw new Error(`PORT không hợp lệ: ${env.PORT}`);
  }

  return Object.freeze({
    port,
    databaseUrl: env.DATABASE_URL,
    apiKey: env.API_KEY,
    debug: env.DEBUG === "true",
  });
}
```

Chương trình dùng nó, file `app.js`:

```js
import { loadConfig } from "./config.js";

const config = loadConfig(process.env);
console.log("Cổng:", config.port + 1, "là cổng kế tiếp");
console.log("Debug:", config.debug);
console.log("Khóa API:", config.apiKey.slice(0, 3) + "***");
```

Chạy `node --env-file=sample.env app.js`, với `sample.env` có `PORT=4000`, `DEBUG=false`:

```text
Cổng: 4001 là cổng kế tiếp
Debug: false
Khóa API: abc***
```

Vì sao viết thế này?

- `loadConfig` nhận `env` làm tham số nên kiểm tra được bằng object thường, không phải sửa `process.env`.
- `env.PORT ?? 3000`: cổng có mặc định hợp lý. Bí mật thì **không** đặt mặc định, thiếu là dừng.
- `env.DEBUG === "true"`: chuỗi `"false"` cũng là "đúng" trong `if`, nên phải so rõ.
- `Object.freeze` chặn nơi khác lỡ tay sửa cấu hình.
- Không in bí mật ra màn hình; nhật ký thường được nhiều người đọc.

## Cùng làm (We Do): `we_do_check.js`

Yêu cầu: kiểm tra `loadConfig` với ba trường hợp: thiếu cả hai biến, cổng sai, và đủ nhưng không có `PORT`.

Điền các chỗ trống. Gợi ý: hàm ném lỗi thì bắt bằng gì?

```js
const good = { DATABASE_URL: "db", API_KEY: "k" };

function attempt(env) {
  ____ {
    return loadConfig(env).port;
  } ____ (error) {
    return ____;
  }
}

console.log(attempt({}));
console.log(attempt({ ...good, PORT: ____ }));
console.log(attempt(good));
```

Đáp án (`we_do_check.js`):

```js
import { loadConfig } from "./config.js";

const good = { DATABASE_URL: "db", API_KEY: "k" };

function attempt(env) {
  try {
    return loadConfig(env).port;
  } catch (error) {
    return error.message;
  }
}

console.log(attempt({}));
console.log(attempt({ ...good, PORT: "tám nghìn" }));
console.log(attempt(good));
```

Kết quả:

```text
Thiếu biến môi trường: DATABASE_URL, API_KEY
PORT không hợp lệ: tám nghìn
3000
```

Báo **tất cả** biến thiếu trong một lần, để người triển khai không phải sửa rồi chạy lại từng biến.

## Tự làm (You Do)

1. **`you_do_1_bool.js`** — viết `toBoolean(text)`: `"true"`, `"1"` là đúng, `"false"`, `"0"`, `undefined` là sai, còn lại ném lỗi. Thử `"1"`, `"false"`, `"yes"`. Kết quả: `true`, `false`, `Không hiểu: yes`.
2. **`you_do_2_list.js`** — biến `ALLOWED_HOSTS="a.vn, b.vn,"` thành mảng. Kết quả: `[ 'a.vn', 'b.vn' ]`.
3. Chạy `PORT=9000 node --env-file=sample.env app.js`. Cổng nào thắng?

# Lỗi hay gặp

## 1. Coi `"false"` là sai

Đoạn này bật chế độ debug (`wrong_boolean.js`):

```js
const env = { DEBUG: "false" };
if (env.DEBUG) {
  console.log("Debug đang bật");
}
```

Kết quả:

```text
Debug đang bật
```

Vì sao: chuỗi khác rỗng luôn "đúng". Cách sửa: `env.DEBUG === "true"`.

## 2. Tưởng `.env` tự được nạp

`process.env.API_KEY` là `undefined` dù `.env` có ghi. Vì sao: Node.js không tự đọc file này. Cách sửa: thêm `--env-file=.env` vào npm script.

## 3. Đưa bí mật xuống trình duyệt

Biến môi trường ở máy chủ thì kín. Khi công cụ đóng gói chép nó vào JavaScript của trang web, ai mở trang cũng đọc được. Cách sửa: khóa bí mật chỉ dùng ở phía máy chủ.

# Tóm tắt

- Cấu hình thay đổi theo nơi chạy thì để trong biến môi trường.
- `process.env` toàn chuỗi; thiếu là `undefined`.
- `node --env-file=.env` khi phát triển; `.env` không lên Git.
- Đọc và kiểm tra một lần lúc khởi động, thiếu thì dừng ngay.

Bài tiếp theo: `006-project-file-organizer` — ghép năm bài đầu thành một công cụ.
