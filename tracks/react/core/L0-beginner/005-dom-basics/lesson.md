---
title: "DOM: thay đổi trang bằng JavaScript"
track: react/core
level: L0
prereqs:
  - tracks/react/core/L0-beginner/004-mini-project-profile-page
  - tracks/nodejs/javascript/L1-junior/015-objects
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting
  - https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector  # trả về null khi không thấy
  - https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelectorAll
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script  # defer
  - https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML  # rủi ro khi chèn chữ của người dùng
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nối file JavaScript vào trang đúng cách và xem kết quả trong Console.
- Tìm phần tử bằng `querySelector`, `querySelectorAll`.
- Sửa chữ, thêm và bỏ class, tạo và xóa phần tử.
- Tạo cả danh sách từ một mảng object.
- Giải thích vì sao không đưa chữ của người dùng vào `innerHTML`.

# Giải thích

Trang ở bài 004 đứng yên: muốn thêm một dự án thì phải sửa file HTML. Ở track JavaScript, bạn đã có mảng và object (bài 015), nhưng chỉ in ra terminal. Bài này nối hai bên lại.

## 1. DOM là gì

Khi mở trang, trình duyệt đọc HTML và dựng một cây các object trong bộ nhớ: `html` chứa `body`, `body` chứa `ul`, `ul` chứa các `li`. Cây đó là **DOM** (Document Object Model). JavaScript sửa cây, màn hình đổi theo ngay.

File HTML trên đĩa không bị sửa. Tải lại trang là về như cũ.

## 2. Nối JavaScript vào trang

```html
<script src="demo.js" defer></script>
```

Đặt trong `<head>`. `defer` nghĩa là chờ dựng xong cây rồi mới chạy, nếu không thì code tìm phần tử lúc nó chưa có.

`console.log` trong trang in vào **Console** của trình duyệt: bấm F12, chọn thẻ Console. Lỗi cũng hiện ở đó, nên luôn mở nó khi viết code cho trang.

## 3. Tìm phần tử

| Lệnh | Trả về |
|---|---|
| `document.querySelector("#title")` | phần tử **đầu tiên** khớp, hoặc `null` |
| `document.querySelectorAll(".drink")` | danh sách **mọi** phần tử khớp, có thể rỗng |

Chuỗi bên trong là selector CSS, đúng như bài 002.

## 4. Sửa, tạo, xóa

| Muốn | Viết |
|---|---|
| Đọc hoặc đổi chữ | `el.textContent` |
| Thêm, bỏ class | `el.classList.add("x")`, `.remove("x")`, `.toggle("x")` |
| Tạo phần tử | `document.createElement("li")` |
| Gắn vào cuối, đầu | `parent.append(el)`, `parent.prepend(el)` |
| Xóa | `el.remove()` |

`createElement` chỉ tạo trong bộ nhớ. Phải `append` thì mới thấy trên trang.

# Ví dụ

## Ví dụ mẫu (I Do): menu hôm nay, `demo.html` và `demo.js`

Trang ban đầu:

```html
<h1 id="title">Menu</h1>
<ul id="menu">
  <li class="drink">Trà</li>
  <li class="drink">Cà phê</li>
</ul>
```

```js
const title = document.querySelector("#title");
console.log(title.textContent);
title.textContent = "Menu hôm nay";

const menu = document.querySelector("#menu");
const juice = document.createElement("li");
juice.className = "drink";
juice.textContent = "Nước cam";
menu.append(juice);

const drinks = document.querySelectorAll(".drink");
console.log(drinks.length);
for (const drink of drinks) {
  console.log(drink.textContent);
}

drinks[1].classList.add("sold-out");
drinks[0].remove();
console.log(menu.children.length);
```

Console in:

```text
Menu
3
Trà
Cà phê
Nước cam
2
```

- Dòng 1 in tên **cũ**, vì `console.log` chạy trước khi đổi.
- Tôi tìm `menu` một lần, cất vào biến rồi dùng lại.
- `querySelectorAll` gọi sau khi thêm nước cam nên đếm được 3. Gọi trước thì chỉ có 2, và danh sách đó không tự dài ra.
- Việc gạch ngang do CSS làm; JavaScript chỉ gắn class `sold-out`. Muốn đổi kiểu thì sửa CSS, không đụng tới code.

Trang bây giờ: tiêu đề "Menu hôm nay", danh sách còn "Cà phê" (gạch ngang) và "Nước cam".

## Cùng làm (We Do): từ mảng ra danh sách

Trang có `<ul id="prices"></ul>` trống và `<p id="count"></p>`. Tạo một `<li>` cho mỗi món. Điền chỗ trống:

```js
const drinks = [
  { name: "Trà", price: 30000 },
  { name: "Cà phê", price: 25000 },
  { name: "Nước cam", price: 40000 },
];

const list = document.querySelector(____);
for (const drink of drinks) {
  const item = document.____("li");
  item.____ = `${drink.name}: ${drink.price} đ`;
  list.____(item);
}
document.querySelector("#count").textContent = `Có ${____} món`;
```

Gợi ý: một phần tử mới đi qua ba bước: tạo, điền chữ, gắn vào trang.

Đáp án (`we_do.js`): `"#prices"`, `createElement`, `textContent`, `append`, `drinks.length`. Trang hiện ba dòng "Trà: 30000 đ", "Cà phê: 25000 đ", "Nước cam: 40000 đ" và "Có 3 món".

Đây là cách làm quan trọng nhất của bài: **dữ liệu nằm trong mảng, trang được tạo ra từ dữ liệu**. React làm đúng việc này, với cách viết gọn hơn.

## Tự làm (You Do)

1. Danh sách lớp có An, Bình, Chi, Dũng; Bình và Dũng mang class `absent`. Viết code: in "Vắng 2 bạn" vào `#summary`, thêm " (vắng)" sau tên hai bạn đó, thêm "Em" vào **đầu** danh sách. Đáp án: `you_do.js`.
2. Trong `we_do.js`, gắn class `cheap` cho món dưới 30000 và cho nó màu xanh bằng CSS.
3. Mở một trang web bất kỳ, vào Console, gõ `document.querySelector("h1").textContent = "Xin chào"`. Tải lại trang thì sao? Vì sao người khác không thấy thay đổi của bạn?

# Lỗi hay gặp

## 1. Script chạy trước khi có phần tử

`broken_too_early.html` nối script trong `<head>` mà quên `defer`:

```text
Uncaught TypeError: Cannot set properties of null (setting 'textContent')
```

Vì sao: lúc script chạy, trình duyệt chưa đọc tới `<body>`, nên `querySelector` trả về `null`. Cách sửa: thêm `defer`. Gõ sai selector cũng ra đúng lỗi này, ví dụ `"title"` thay cho `"#title"`.

## 2. Coi danh sách như một phần tử

```js
document.querySelectorAll(".drink").classList.add("sold-out");
```

```text
Uncaught TypeError: Cannot read properties of undefined (reading 'add')
```

Vì sao: `querySelectorAll` trả về danh sách; danh sách không có `classList`. Cách sửa: dùng vòng `for...of`, làm với từng phần tử.

## 3. Đưa chữ của người dùng vào `innerHTML`

`innerHTML` đọc chuỗi như HTML. Bình luận dưới đây do người lạ viết:

```js
const comment = 'Ngon! <img src="khong-co.png" onerror="console.log(\'code lạ đã chạy\')">';

document.querySelector("#unsafe").innerHTML = comment;
document.querySelector("#safe").textContent = comment;
```

Console in `code lạ đã chạy`: code trong bình luận đã chạy trên trang của bạn. Với cách này, kẻ xấu có thể lấy thông tin của người đang xem. Kiểu tấn công này tên là **XSS**. Cách sửa: `textContent`, vì nó luôn coi chuỗi là chữ thường, dấu `<` hiện ra đúng là dấu `<`.

## 4. Tạo rồi mà không thấy

Đã `createElement`, đã điền chữ, trang vẫn trống. Vì sao: quên `append`.

# Tóm tắt

- DOM là cây object trình duyệt dựng từ HTML; sửa cây là sửa trang.
- Nối script bằng `defer`; xem Console để thấy lỗi.
- `querySelector` cho một phần tử hoặc `null`; `querySelectorAll` cho danh sách.
- Tạo phần tử: `createElement`, điền `textContent`, `append`.
- Chữ của người dùng đi vào `textContent`, không vào `innerHTML`.

Bài tiếp theo: `006-dom-events` — cho trang phản hồi khi người dùng bấm và gõ.
