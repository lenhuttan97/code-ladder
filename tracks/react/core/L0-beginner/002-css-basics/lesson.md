---
title: "CSS: màu, chữ và khoảng cách"
track: react/core
level: L0
prereqs:
  - tracks/react/core/L0-beginner/001-html-basics
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics
  - https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascade/Specificity  # id, class, thẻ
  - https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascade/Inheritance  # thuộc tính nào được thừa kế
  - https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing  # content-box là mặc định
  - https://developer.mozilla.org/en-US/docs/Web/CSS/font-family
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nối file CSS vào trang và viết quy tắc với selector thẻ, class, id.
- Tính bề rộng thật của một hộp từ `width`, `padding`, `border`.
- Đoán quy tắc nào thắng khi hai quy tắc đụng nhau.
- Dùng công cụ của trình duyệt để xem vì sao một kiểu không ăn.

# Giải thích

Bài 001 viết nội dung. **CSS** quyết định nội dung đó trông thế nào. Tách riêng hai phần thì đổi giao diện cả trang chỉ cần sửa một file.

## 1. Một quy tắc CSS

```css
.price {
  color: #8a4312;
  font-weight: bold;
}
```

- `.price` là **selector**: chọn phần tử nào.
- Mỗi dòng bên trong là `thuộc-tính: giá-trị;`. Dấu `;` tách các dòng.

Nối vào trang bằng một dòng trong `<head>`:

```html
<link rel="stylesheet" href="demo.css">
```

## 2. Ba loại selector

| Viết | Chọn | Trong HTML |
|---|---|---|
| `p` | mọi thẻ `<p>` | `<p>` |
| `.price` | mọi phần tử có class `price` | `<p class="price">` |
| `#tea` | phần tử có id `tea` | `<p id="tea">` |

Dùng **class** cho hầu hết mọi thứ: một class đặt được lên nhiều phần tử, một phần tử mang được nhiều class (`class="btn btn-primary"`). Dấu chấm chỉ viết trong CSS, không viết trong HTML.

## 3. Box model: phần tử nào cũng là một cái hộp

Từ trong ra ngoài: **nội dung**, `padding` (đệm bên trong viền), `border` (viền), `margin` (khoảng cách với hộp khác).

Mặc định, `width` chỉ tính phần nội dung. Hộp `width: 200px; padding: 20px; border: 5px solid` rộng thật:

```text
200 + 20×2 + 5×2 = 250px
```

Khó tính, nên hầu hết dự án đặt ở đầu file:

```css
* {
  box-sizing: border-box;
}
```

`*` là mọi phần tử. Từ đó `width` đã gồm cả padding và viền: ghi 200 là rộng 200.

## 4. Quy tắc nào thắng

Hai quy tắc cùng đặt `color` cho một phần tử thì xét lần lượt:

1. **Selector cụ thể hơn thắng**: id thắng class, class thắng thẻ. Thứ tự viết không quan trọng.
2. Cụ thể ngang nhau thì **quy tắc viết sau thắng**.

Còn khi không có quy tắc nào chọn phần tử đó, một số thuộc tính được **thừa kế** từ phần tử cha: màu chữ, phông chữ, cỡ chữ. Viền, padding, margin thì không.

# Ví dụ

## Ví dụ mẫu (I Do): menu có thẻ món, `demo.html` và `demo.css`

Phần thân trang:

```html
<h1>Quán Nắng</h1>
<p>Mở cửa từ 8 giờ.</p>

<article class="card">
  <h2>Trà</h2>
  <p class="price">30.000 đ</p>
</article>

<article class="card">
  <h2>Cà phê</h2>
  <p class="price">25.000 đ</p>
</article>
```

Mỗi món là một hộp giống nhau nên tôi đặt chung class `card`. Giá có kiểu riêng nên thêm class `price`.

```css
* {
  box-sizing: border-box;
}

body {
  font-family: system-ui, sans-serif;
  line-height: 1.5;
  color: #2b2b2b;
  background: #fdf8f3;
}

h1 {
  color: #8a4312;
}

.card {
  width: 240px;
  padding: 16px;
  border: 1px solid #d9c3b0;
  border-radius: 8px;
  margin-bottom: 12px;
  background: #ffffff;
}

.price {
  color: #8a4312;
  font-weight: bold;
}
```

- `body` đặt màu chữ và phông; mọi phần tử bên trong thừa kế, không phải lặp lại.
- `system-ui` là phông của hệ điều hành; `sans-serif` là phương án dự phòng.
- `.card` rộng đúng 240px dù có padding và viền, nhờ `border-box`.
- `margin-bottom` tạo khoảng cách **giữa** hai thẻ, `padding` tạo khoảng cách từ viền **tới chữ**.

## Ví dụ mẫu, tiếp: ai thắng? `cascade.html`

```css
#tea { color: green; }
.price { color: blue; }
p { color: red; }

.note { color: gray; }
.note { color: purple; }

ul { color: teal; border: 1px solid teal; }
```

```html
<p id="tea" class="price">Trà</p>
<p class="price">Cà phê</p>
<p>Nước cam</p>
<p class="note">Hết đá</p>
<ul>
  <li>Bánh mì</li>
</ul>
```

| Phần tử | Màu | Vì sao |
|---|---|---|
| Trà | xanh lá (`green`) | khớp cả ba quy tắc đầu, id thắng |
| Cà phê | xanh dương (`blue`) | class thắng thẻ, dù `p` viết sau |
| Nước cam | đỏ (`red`) | chỉ khớp `p` |
| Hết đá | tím (`purple`) | hai class ngang nhau, viết sau thắng |
| Bánh mì | xanh mòng két (`teal`) | không quy tắc nào chọn `li`, thừa kế màu của `ul`; viền thì không thừa kế |

## Xem trong trình duyệt

Bấm chuột phải vào phần tử, chọn **Inspect** (Kiểm tra). Khung Styles liệt kê các quy tắc đang áp dụng, cái thắng ở trên, cái thua bị **gạch ngang**. Khung Computed vẽ box model với số thật. Kiểu không ăn thì nhìn vào đây trước khi đoán.

## Cùng làm (We Do): nhãn "Mới"

Làm một nhãn nhỏ chữ trắng nền xanh, đệm 2px trên dưới và 8px hai bên:

```html
<p>Trà đào <span ____="badge">Mới</span></p>
```

```css
____ {
  color: #ffffff;
  ____: #1f6f43;
  ____: 2px 8px;
  border-radius: 4px;
}
```

`<span>` là hộp không có ý nghĩa riêng, dùng để bọc vài chữ trong dòng.

Gợi ý: khoảng cách từ mép nền tới chữ nằm *trong* hay *ngoài* hộp?

Đáp án (`we_do.css`): `class`, `.badge`, `background`, `padding`.

## Tự làm (You Do)

1. Tính trên giấy bề rộng thật của hộp `width: 300px; padding: 10px; border: 2px solid`, khi có và khi không có `border-box`. Sửa số trong `box_model.html` rồi xem khung Computed.
2. Làm hai nút: "Xem menu" chữ nâu nền trắng, "Đặt bàn" chữ trắng nền nâu. Phần giống nhau chỉ viết một lần, trong class `btn`. Đáp án: `you_do.html`, `you_do.css`.
3. Trong `cascade.html`, làm cho "Cà phê" có màu đỏ mà **không** sửa ba quy tắc đầu và không dùng id.

Đáp án câu 1 và 3 ở câu 3 và 6 của `quiz.md`.

# Lỗi hay gặp

CSS sai không báo lỗi. Trình duyệt bỏ qua phần nó không hiểu.

## 1. Quên dấu chấm trước class

```css
price { color: blue; }
```

Giá vẫn màu đen (`broken_selector.html`). Vì sao: `price` tìm thẻ `<price>`, không có thẻ nào như vậy. Cách sửa: `.price`.

## 2. Quên dấu chấm phẩy

```css
.price { color: blue
         font-weight: bold; }
```

Mất **cả hai**: không xanh, cũng không đậm. Vì sao: thiếu `;` nên trình duyệt đọc cả cụm thành một giá trị vô nghĩa rồi bỏ. Cách sửa: thêm `;` sau `blue`.

## 3. Sửa CSS mà quy tắc khác vẫn thắng

Bạn viết `.price { color: blue; }` ở cuối file mà chữ vẫn xanh lá. Vì sao: có một quy tắc `#tea` cụ thể hơn. Cách sửa: tìm quy tắc thắng trong Styles, đổi nó thành class. Đừng chữa bằng `!important`: lần sau bạn lại cần một `!important` khác.

## 4. Sửa file mà trang không đổi

Kiểm tra lần lượt: đã lưu file chưa, tên trong `href` có đúng không, đã tải lại trang chưa. Trong Styles không thấy tên file của bạn nghĩa là file chưa được nối.

# Tóm tắt

- Quy tắc CSS gồm selector và các dòng `thuộc-tính: giá-trị;`.
- Ưu tiên class; id quá cụ thể nên khó ghi đè.
- Hộp: nội dung, padding, border, margin. Đặt `box-sizing: border-box` để `width` là bề rộng thật.
- Cụ thể hơn thắng; ngang nhau thì viết sau thắng; chữ và màu được thừa kế.

Bài tiếp theo: `003-css-layout` — xếp các hộp cạnh nhau và đổi theo màn hình.
