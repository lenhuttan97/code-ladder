---
title: "HTML: nội dung của trang web"
track: react/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements  # ý nghĩa từng thẻ
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label  # for nối với id
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img  # alt
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input  # type, name, required
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết một trang HTML đủ khung và mở nó bằng trình duyệt.
- Chọn thẻ theo ý nghĩa: tiêu đề, đoạn, danh sách, link, ảnh.
- Viết form có nhãn nối đúng với từng ô nhập.
- Tìm ra lỗi quên đóng thẻ, thiếu `for`, thiếu `name`.

# Giải thích

Đây là bài đầu của track, không cần biết lập trình. React, học từ bài 008, cuối cùng cũng tạo ra HTML, nên hiểu HTML trước thì về sau đỡ vướng.

Bạn cần một trình soạn thảo (ví dụ VS Code) và một trình duyệt. Tạo file `index.html`, bấm đúp để mở. Sửa xong thì lưu và tải lại trang.

## 1. Thẻ, phần tử, thuộc tính

**HTML** cho trình duyệt biết trang có những gì, và mỗi phần *là* gì.

```html
<a href="#menu">Menu</a>
```

- `<a>` là **thẻ mở**, `</a>` là **thẻ đóng** (có dấu `/`). Cả cụm gọi là một **phần tử**.
- `href="#menu"` là **thuộc tính**: thông tin thêm, viết trong thẻ mở.
- Phần tử nằm lồng trong nhau. Cái nào mở sau thì đóng trước.
- Vài thẻ không có nội dung nên không có thẻ đóng: `<img>`, `<input>`, `<meta>`.

## 2. Khung của mọi trang

- `<!doctype html>`: dòng đầu, báo đây là HTML hiện đại.
- `<html lang="vi">`: bao cả trang, cho biết ngôn ngữ để máy đọc màn hình phát âm đúng.
- `<head>`: thông tin *về* trang. `<meta charset="utf-8">` giúp chữ tiếng Việt không bị vỡ; `<title>` là tên trên thẻ trình duyệt.
- `<body>`: những gì người dùng thấy.

## 3. Chọn thẻ theo ý nghĩa

| Muốn | Thẻ |
|---|---|
| Tên trang, chỉ một lần | `<h1>` |
| Tên từng phần, từng mục con | `<h2>`, `<h3>` |
| Đoạn văn | `<p>` |
| Danh sách không cần thứ tự / có thứ tự | `<ul>` / `<ol>`, mỗi mục là `<li>` |
| Đi tới chỗ khác | `<a href="…">` |
| Ảnh | `<img src="…" alt="…">` |
| Đầu trang, menu, phần chính, chân trang | `<header>`, `<nav>`, `<main>`, `<footer>` |

Đừng chọn `<h1>` vì "chữ nó to": cỡ chữ là việc của CSS ở bài sau. Người mù dùng máy đọc màn hình nhảy theo các tiêu đề, và công cụ tìm kiếm cũng dựa vào đó để hiểu trang.

`alt` là câu mô tả ảnh, được đọc lên khi không thấy ảnh. Ảnh chỉ để trang trí thì ghi `alt=""`.

## 4. Form

Form là nơi người dùng gửi thông tin cho trang. Mỗi ô nhập cần ba thứ:

- `id`: tên riêng của ô trên trang, để nhãn tìm tới.
- `<label for="…">`: nhãn, với `for` trùng `id` của ô. Bấm vào nhãn thì con trỏ nhảy vào ô.
- `name`: tên của dữ liệu khi gửi đi.

`type` chọn kiểu ô (`email`, `number`), `required` bắt phải điền. Trình duyệt tự kiểm tra hai thứ này.

# Ví dụ

## Ví dụ mẫu (I Do): trang của Quán Nắng, `demo.html`

Trước khi viết thẻ, tôi viết ra trang có gì: tên quán, menu dẫn tới hai phần, danh sách món, form đặt bàn, địa chỉ.

```html
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <title>Quán Nắng</title>
</head>
<body>
  <header>
    <h1>Quán Nắng</h1>
    <nav>
      <a href="#menu">Menu</a>
      <a href="#booking">Đặt bàn</a>
    </nav>
  </header>

  <main>
    <p>Quán nước nhỏ ở góc phố, mở cửa từ <strong>8 giờ</strong> đến 22 giờ.</p>

    <h2 id="menu">Menu</h2>
    <img src="tea.svg" alt="Cốc trà nóng bốc khói" width="120" height="120">
    <ul>
      <li>Trà: 30.000 đ</li>
      <li>Cà phê: 25.000 đ</li>
    </ul>

    <h2 id="booking">Đặt bàn</h2>
    <form>
      <label for="name">Tên của bạn</label>
      <input id="name" name="name" required>

      <label for="guests">Số người</label>
      <input id="guests" name="guests" type="number" min="1" value="2">

      <button>Đặt bàn</button>
    </form>
  </main>

  <footer>
    <p>12 Hàng Bài, Hà Nội</p>
  </footer>
</body>
</html>
```

Các quyết định của tôi:

- Tên quán là `<h1>`; "Menu" và "Đặt bàn" là hai phần của trang nên là `<h2>`.
- Hai món không có thứ tự trước sau nên dùng `<ul>`.
- `href="#menu"` nhảy tới phần tử có `id="menu"` trên cùng trang. Muốn tới trang khác thì ghi địa chỉ đầy đủ.
- "Số người" dùng `type="number"` với `min="1"`, để không ai đặt bàn cho 0 người.

Mở trang, bạn thấy chữ đen nền trắng, tiêu đề to, danh sách có chấm đầu dòng. Chưa đẹp, nhưng đủ nội dung. Thử hai việc: bấm vào chữ "Tên của bạn" (con trỏ nhảy vào ô), rồi bấm "Đặt bàn" khi chưa điền tên (trình duyệt chặn lại và nhắc).

## Cùng làm (We Do): cách pha trà

Viết phần `<body>` cho một công thức: tên, các bước theo thứ tự, một link. Điền chỗ trống:

```html
<main>
  <____>Cách pha trà</____>
  <h2>Các bước</h2>
  <____>
    <li>Đun nước tới 90 độ.</li>
    <li>Cho trà vào ấm, rót nước.</li>
    <____>Chờ 3 phút.</____>
  </____>
  <p>Xem thêm ở <a ____="https://vi.wikipedia.org/wiki/Trà">bài viết về trà</a>.</p>
</main>
```

Gợi ý: đảo thứ tự các bước thì có còn đúng không?

Đáp án (`we_do.html`): `h1`, `ol`, `li`, `href`. `<ol>` tự đánh số 1, 2, 3; thêm một bước ở giữa thì số tự đổi.

## Tự làm (You Do)

1. Thêm món "Nước cam: 40.000 đ" và một dòng "Nghỉ thứ Hai" vào `demo.html`.
2. Viết trang "Góp ý cho quán" có ô email bắt buộc, ô nội dung nhiều dòng (`<textarea>`) và nút Gửi. Bấm vào nhãn nào thì ô đó phải được chọn. Đáp án: `you_do.html`.
3. Viết một trang về sở thích của bạn, có `<h1>`, hai `<h2>`, một ảnh có `alt`, một danh sách. Đọc riêng các tiêu đề: người lạ có hiểu trang nói gì không?

# Lỗi hay gặp

Trình duyệt gần như không báo lỗi HTML. Nó đoán ý bạn rồi vẽ tiếp, nên phải nhìn kết quả.

## 1. Quên đóng thẻ

```html
<p>Mở cửa từ <strong>8 giờ đến 22 giờ.</p>
<p>Nghỉ thứ Hai.</p>
```

Kết quả: "8 giờ đến 22 giờ." đậm cả, và đoạn "Nghỉ thứ Hai." ở dưới **cũng đậm**. Vì sao: `<strong>` chưa đóng nên trình duyệt kéo nó sang đoạn sau. Cách sửa: `<strong>8 giờ</strong>`.

## 2. Nhãn không nối với ô

```html
<label>Tên của bạn</label>
<input id="name">
```

Nhìn vẫn đúng, nhưng bấm vào nhãn không có gì xảy ra, và máy đọc màn hình không biết ô này để làm gì. Cách sửa: `<label for="name">`.

## 3. Thiếu `name`

```html
<form>
  <label for="customer">Tên</label>
  <input id="customer" value="Lan">
  <label for="item">Món</label>
  <input id="item" name="item" value="Trà">
</form>
```

Khi gửi, dữ liệu chỉ có `item=Trà`; tên khách biến mất mà không báo gì. Vì sao: ô không có `name` thì không được gửi. `id` không thay được cho `name`.

## 4. Ảnh không hiện

Chỉ thấy câu `alt` thay cho ảnh. Vì sao: đường dẫn trong `src` sai. `src="tea.svg"` nghĩa là file nằm **cùng thư mục** với trang; `TEA.svg` và `tea.svg` là hai file khác nhau trên nhiều máy chủ.

# Tóm tắt

- HTML mô tả nội dung và ý nghĩa; hình thức để cho CSS.
- Khung trang: `doctype`, `html lang`, `head` (có `charset`, `title`), `body`.
- Một `<h1>`, rồi `<h2>`, `<h3>` theo cấp; danh sách dùng `<ul>` hoặc `<ol>`.
- Ảnh có `alt`; ô nhập có `id`, `name` và `<label for>`.

Bài tiếp theo: `002-css-basics` — thêm màu, chữ và khoảng cách.
