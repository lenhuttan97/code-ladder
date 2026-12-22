---
title: "Buffer: dữ liệu dạng byte"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/004-fs-path
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/buffer.html
  - https://developer.mozilla.org/en-US/docs/Glossary/Base64
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đổi qua lại giữa chuỗi và byte với UTF-8, hex, base64.
- Giải thích vì sao số ký tự khác số byte với tiếng Việt.
- Nhận ra loại file qua vài byte đầu.
- Ghép nhiều mảnh dữ liệu mà không làm vỡ chữ có dấu.

# Giải thích

Bài 004: đọc file mà quên `"utf8"` thì nhận `<Buffer 61 62 63>`. Ảnh, nhạc, file nén không phải là chữ, chúng luôn ở dạng này.

## 1. Byte và bảng mã

Máy tính lưu mọi thứ bằng **byte**, mỗi byte là số từ 0 tới 255. **Buffer** là một dãy byte. **Bảng mã** quy định dãy byte nào ứng với chữ nào. **UTF-8** dùng 1 byte cho chữ cái tiếng Anh, 2–3 byte cho chữ có dấu tiếng Việt, 4 byte cho phần lớn emoji.

Node.js in Buffer dưới dạng **hex**, mỗi byte hai ký tự: `61` là 97, chữ `a`.

## 2. Tạo và đổi

- `Buffer.from("trà", "utf8")`: chuỗi → byte.
- `buffer.toString("utf8")`: byte → chuỗi.
- `Buffer.alloc(4)`: 4 byte toàn 0.
- `buffer.length`: số **byte**. `buffer[0]`: byte đầu, dạng số.

## 3. Hex và base64

Cả hai viết byte thành chữ an toàn để gửi qua nơi chỉ nhận văn bản:

- **hex**: 1 byte thành 2 ký tự, dễ đọc khi tìm lỗi.
- **base64**: 3 byte thành 4 ký tự, gọn hơn. Dùng nhúng ảnh nhỏ vào HTML, gửi file trong JSON.

Base64 **không phải mã hóa bảo mật**: ai cũng giải ngược được.

## 4. Cắt byte có thể vỡ chữ

Dữ liệu từ mạng và file lớn đến theo từng mảnh. Mảnh có thể cắt giữa một chữ có dấu. Đổi từng mảnh sang chuỗi thì chữ đó hỏng. Hãy ghép byte trước bằng `Buffer.concat`, rồi mới đổi.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `bytes.js`

```js
const text = "trà";
const bytes = Buffer.from(text, "utf8");
console.log(bytes);
console.log("ký tự:", text.length, "byte:", bytes.length);

console.log("hex:", bytes.toString("hex"));
console.log("base64:", bytes.toString("base64"));
console.log("về lại:", Buffer.from("dHLDoA==", "base64").toString("utf8"));

const pngSignature = Buffer.from("89504e470d0a1a0a", "hex");
const file = Buffer.concat([pngSignature, Buffer.from("...")]);
console.log("Là PNG:", file.subarray(0, 8).equals(pngSignature));
```

Kết quả:

```text
<Buffer 74 72 c3 a0>
ký tự: 3 byte: 4
hex: 7472c3a0
base64: dHLDoA==
về lại: trà
Là PNG: true
```

Vì sao như vậy?

- `à` chiếm hai byte `c3 a0`. Giới hạn "tối đa 100 byte" của một hệ thống khác vì vậy không phải là 100 ký tự.
- Mọi file PNG đều bắt đầu bằng 8 byte cố định. Kiểm tra byte đáng tin hơn đuôi file, vì đuôi thì ai cũng đổi được.
- So hai Buffer bằng `equals`, không dùng `===`.

## Cùng làm (We Do): `we_do_chunks.js`

Yêu cầu: `"trà đá"` đến thành các mảnh 3 byte. Ghép lại đúng.

Điền các chỗ trống. Gợi ý: làm trên byte trước, trên chữ sau.

```js
const chunks = [];
for (let i = 0; i < bytes.length; i += 3) {
  chunks.push(bytes.subarray(____, ____));
}
const wrong = chunks.map((chunk) => chunk.toString("utf8")).join("");
const right = Buffer.____(chunks).____;
```

Đáp án (`we_do_chunks.js`):

```js
const bytes = Buffer.from("trà đá", "utf8");
const chunks = [];
for (let i = 0; i < bytes.length; i += 3) {
  chunks.push(bytes.subarray(i, i + 3));
}
console.log(chunks);

const wrong = chunks.map((chunk) => chunk.toString("utf8")).join("");
const right = Buffer.concat(chunks).toString("utf8");
console.log(wrong === "trà đá", right);
console.log("Số ký tự hỏng:", wrong.split("\uFFFD").length - 1);
```

Kết quả:

```text
[ <Buffer 74 72 c3>, <Buffer a0 20 c4>, <Buffer 91 c3 a1> ]
false trà đá
Số ký tự hỏng: 4
```

Mảnh đầu kết thúc bằng `c3`, nửa đầu của `à`. Đổi riêng mảnh đó thì ra ký tự thay thế `U+FFFD`, thường hiện thành dấu hỏi trong hình thoi. Thấy ký tự đó trong dữ liệu là biết byte đã bị cắt hoặc đọc sai bảng mã.

## Tự làm (You Do)

1. **`you_do_1_size.js`** — in số byte UTF-8 của `"abc"`, `"ế"`, `"😀"` bằng `Buffer.byteLength`. Kết quả: `3 3 4`.
2. **`you_do_2_data_url.js`** — tạo data URL cho nội dung `<svg/>`: `data:image/svg+xml;base64,` cộng nội dung base64. Kết quả: `data:image/svg+xml;base64,PHN2Zy8+`.
3. **`you_do_3_jpeg.js`** — file JPEG bắt đầu bằng `ff d8 ff`. Viết `detect(buffer)` trả về `"png"`, `"jpeg"` hoặc `"unknown"`. Thử ba Buffer. Kết quả: `png jpeg unknown`.

# Lỗi hay gặp

## 1. Coi base64 là mã hóa

Lưu mật khẩu dạng base64 rồi yên tâm. Ai cũng đọc được bằng một dòng `Buffer.from(x, "base64")`. Cách sửa: mật khẩu phải được **băm** bằng thuật toán chuyên dụng (học ở `nodejs/core` L2 về crypto).

## 2. Đếm nhầm ký tự với byte

Đoạn này báo sai kích thước (`wrong_length.js`):

```js
const body = "đá";
console.log("Content-Length sai:", body.length);
console.log("Content-Length đúng:", Buffer.byteLength(body));
```

Kết quả:

```text
Content-Length sai: 2
Content-Length đúng: 4
```

Vì sao: máy khách đọc đúng 2 byte rồi dừng, mất nửa nội dung. Cách sửa: `Buffer.byteLength`.

## 3. `subarray` dùng chung bộ nhớ

Đoạn này sửa luôn bản gốc (`wrong_shared.js`):

```js
const original = Buffer.from("abc");
const part = original.subarray(0, 1);
part[0] = 122;
console.log(original.toString());
```

Kết quả:

```text
zbc
```

Vì sao: `subarray` là cửa sổ nhìn vào cùng vùng nhớ, không phải bản sao (khác `slice` của mảng). Cách sửa: `Buffer.from(original.subarray(0, 1))`.

# Tóm tắt

- Buffer là dãy byte; `length` là số byte, không phải số chữ.
- `Buffer.from(text)`, `toString("utf8" | "hex" | "base64")`.
- Ghép mảnh bằng `Buffer.concat` rồi mới đổi sang chuỗi.
- Base64 không bảo mật gì; `subarray` không sao chép.

Bài tiếp theo: `009-streams` — xử lý file lớn từng mảnh một.
