---
title: "Sự kiện: phản hồi người dùng"
track: react/core
level: L0
prereqs:
  - tracks/react/core/L0-beginner/005-dom-basics
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events
  - https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener
  - https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event  # bấm nút hoặc Enter đều gửi
  - https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button  # type mặc định là submit
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Gắn hàm xử lý cho sự kiện `click`, `input`, `submit`.
- Đọc giá trị ô nhập đúng lúc.
- Chặn trang tải lại khi gửi form bằng `preventDefault`.
- Phân biệt đưa hàm và gọi hàm.

# Giải thích

Code ở bài 005 chạy một lần lúc mở trang rồi thôi. Trang thật thì phải chờ: người dùng bấm lúc nào, code chạy lúc đó.

## 1. Sự kiện và hàm xử lý

**Sự kiện** (event) là điều vừa xảy ra trên trang: bấm chuột, gõ phím, gửi form. Bạn dặn trước trình duyệt: "khi có sự kiện này trên phần tử này, hãy gọi hàm này".

```js
button.addEventListener("click", greet);
```

Viết `greet`, **không** viết `greet()`. Không có ngoặc là *đưa* hàm cho trình duyệt giữ; có ngoặc là *gọi* ngay lập tức. Giống như đưa số điện thoại cho ai đó để họ gọi khi cần, chứ không phải gọi luôn lúc này.

Hàm mũi tên viết tại chỗ cũng được: `addEventListener("click", () => { … })`.

## 2. Ba sự kiện dùng nhiều nhất

| Sự kiện | Khi nào | Gắn vào |
|---|---|---|
| `click` | bấm chuột, chạm, hoặc Enter/Space khi đang ở nút | nút |
| `input` | mỗi lần nội dung ô thay đổi | ô nhập |
| `submit` | gửi form, bằng nút hoặc phím Enter | `<form>` |

Hàm xử lý nhận một object `event`. `event.target` là phần tử nơi sự kiện xảy ra.

## 3. Đọc ô nhập

Chữ trong ô nằm ở `.value`, luôn là **chuỗi**, kể cả khi `type="number"`. Muốn tính toán thì đổi bằng `Number(...)`.

## 4. Form và hành vi mặc định

Khi gửi form, trình duyệt có sẵn một việc: gửi dữ liệu tới máy chủ và **tải lại trang**. Muốn tự xử lý bằng JavaScript thì chặn việc đó ở dòng đầu:

```js
event.preventDefault();
```

Nghe `submit` trên form chứ đừng nghe `click` trên nút: người dùng còn gửi bằng phím Enter.

# Ví dụ

## Ví dụ mẫu (I Do): đặt nước, `demo.html` và `demo.js`

```html
<h1>Đặt món</h1>
<p>Số ly: <span id="count">0</span></p>
<button id="add" type="button">Thêm một ly</button>

<form id="order">
  <label for="name">Tên</label>
  <input id="name" name="name">
  <p id="hint"></p>
  <button>Đặt</button>
</form>
<p id="message" role="status"></p>
```

`role="status"` giúp máy đọc màn hình đọc lên thông báo khi nó đổi.

```js
let cups = 0;
const count = document.querySelector("#count");
const nameInput = document.querySelector("#name");
const hint = document.querySelector("#hint");
const message = document.querySelector("#message");

document.querySelector("#add").addEventListener("click", () => {
  cups += 1;
  count.textContent = cups;
});

nameInput.addEventListener("input", (event) => {
  hint.textContent = `${event.target.value.length} ký tự`;
});

document.querySelector("#order").addEventListener("submit", (event) => {
  event.preventDefault();
  const name = nameInput.value.trim();
  if (name === "" || cups === 0) {
    message.textContent = "Cần tên và ít nhất một ly.";
    return;
  }
  message.textContent = `${name} đã đặt ${cups} ly.`;
});
```

- `cups` là dữ liệu, `#count` chỉ để hiện. Tôi tăng `cups` rồi chép ra trang, không đọc ngược số từ trang.
- Nút "Thêm một ly" có `type="button"`. Nút trong form mà không ghi `type` thì mặc định là `submit`; ghi rõ từ đầu cho khỏi nhầm.
- Trong hàm `submit`, tôi chặn tải lại trước tiên, rồi mới kiểm tra. Dữ liệu chưa đủ thì báo và `return` để dừng.
- `trim()` bỏ dấu cách hai đầu, nên gõ toàn dấu cách cũng tính là trống.

Thử theo thứ tự này:

| Làm | Thấy |
|---|---|
| Bấm "Đặt" ngay | Cần tên và ít nhất một ly. |
| Bấm "Thêm một ly" hai lần | Số ly: 2 |
| Gõ `Lan` | 3 ký tự |
| Bấm "Đặt", hoặc Enter trong ô tên | Lan đã đặt 2 ly. |

## Cùng làm (We Do): tính tiền khi đang gõ

Ô `#price` là giá một ly, `#total` là tiền ba ly. Tổng đổi theo từng phím gõ; nút `#reset` đưa giá về 30000. Điền chỗ trống:

```js
const price = document.querySelector("#price");
const total = document.querySelector("#total");

function showTotal() {
  total.textContent = Number(price.____) * 3;
}

price.addEventListener(____, ____);

document.querySelector("#reset").addEventListener("click", () => {
  price.value = 30000;
  ____;
});
```

Gợi ý: chỗ trống thứ ba và thứ tư đều là `showTotal`, nhưng một chỗ có ngoặc, một chỗ không. Chỗ nào cần chạy ngay?

Đáp án (`we_do.js`): `value`, `"input"`, `showTotal`, `showTotal()`. Gõ 20000 thì tổng là 60000. Dòng cuối phải gọi tay, vì đổi `.value` bằng code **không** tạo ra sự kiện `input`.

## Tự làm (You Do)

1. Có hai nút `.vote` là "Trà" và "Cà phê". Bấm nút nào thì `#chosen` hiện "Bạn chọn …". Dùng một vòng lặp và `event.target`. Đáp án: `you_do.js`.
2. Trong `demo.js`, thêm nút "Bớt một ly", không cho xuống dưới 0.
3. Sau khi đặt thành công, xóa ô tên, đưa số ly về 0. Nhớ đổi cả biến lẫn chữ trên trang. Dòng "3 ký tự" có tự mất không? Vì sao?

# Lỗi hay gặp

## 1. Gọi hàm thay vì đưa hàm

```js
function greet() {
  console.log("Xin chào");
}

document.querySelector("#hello").addEventListener("click", greet());
```

Mở trang là thấy "Xin chào" ngay, bấm nút thì không có gì. Vì sao: `greet()` chạy liền và trả về `undefined`, nên trình duyệt chẳng giữ hàm nào. Cách sửa: bỏ ngoặc.

## 2. Quên `preventDefault`

```js
document.querySelector("#order").addEventListener("submit", () => {
  document.querySelector("#message").textContent = "Đã đặt";
});
```

Chữ "Đã đặt" lóe lên rồi mất, địa chỉ có thêm `?name=Lan`. Vì sao: trình duyệt gửi form và tải lại trang. Cách sửa: nhận `event` và gọi `event.preventDefault()` ở dòng đầu.

## 3. Đọc `value` quá sớm

```js
const name = document.querySelector("#name").value;

document.querySelector("#hello").addEventListener("click", () => {
  document.querySelector("#message").textContent = `Chào ${name}!`;
});
```

Gõ "Lan" rồi bấm nút, trang hiện `Chào !`. Vì sao: `.value` được đọc một lần lúc mở trang, khi ô còn trống, và `name` giữ mãi chuỗi rỗng đó. Cách sửa: đọc `.value` **bên trong** hàm xử lý.

## 4. Cộng ra "300003"

`price.value + 3` với ô ghi 30000 cho `"300003"`. Vì sao: `value` là chuỗi, nên `+` nối chuỗi. Cách sửa: `Number(price.value) + 3`.

# Tóm tắt

- `el.addEventListener("tên", hàm)`: đưa hàm, không có ngoặc.
- `click` cho nút, `input` cho ô nhập, `submit` cho form.
- `.value` là chuỗi, và phải đọc trong hàm xử lý.
- Xử lý form: `event.preventDefault()` trước, kiểm tra dữ liệu, rồi làm.
- Giữ dữ liệu trong biến, chép ra trang để hiện.

Bài tiếp theo: `007-mini-project-dom-todo` — ghép lại thành danh sách việc cần làm.
