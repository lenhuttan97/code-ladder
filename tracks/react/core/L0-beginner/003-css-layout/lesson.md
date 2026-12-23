---
title: "Bố cục và màn hình lớn nhỏ"
track: react/core
level: L0
prereqs:
  - tracks/react/core/L0-beginner/002-css-basics
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout
  - https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout/Basic_concepts_of_flexbox
  - https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Basic_concepts_of_grid_layout
  - https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport  # vì sao cần thẻ viewport
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Xếp các phần tử thành một hàng bằng Flexbox và căn chúng.
- Chia trang thành cột bằng Grid.
- Đổi số cột theo bề rộng màn hình bằng media query.
- Tìm nguyên nhân trang bị cuộn ngang trên điện thoại.

# Giải thích

Ở bài 002, các hộp xếp chồng từ trên xuống. Đó là cách mặc định. Bài này đặt chúng cạnh nhau, và làm trang dùng được trên cả điện thoại lẫn máy tính.

Flexbox và Grid giống nhau ở một điểm: bạn đặt `display` lên hộp **cha**, và các hộp **con trực tiếp** sẽ được xếp.

## 1. Flexbox: một hàng

```css
.top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
}
```

- `justify-content` chia chỗ theo **chiều ngang**: `flex-start` (dồn trái), `center`, `space-between` (hai đầu sát mép).
- `align-items` căn theo **chiều dọc**.
- `gap` là khoảng cách giữa các con.

## 2. Grid: chia cột

```css
.cards {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
```

`grid-template-columns` ghi bề rộng từng cột. `fr` là một phần của chỗ còn lại: `1fr 1fr` là hai cột bằng nhau, `1fr 200px` là cột phải 200px, cột trái lấy hết phần còn lại. `repeat(4, 1fr)` là viết gọn của bốn lần `1fr`.

**Chọn cái nào?** Một hàng nút, một thanh menu: Flexbox. Nhiều hàng nhiều cột thẳng nhau: Grid.

## 3. Media query: đổi theo màn hình

```css
@media (min-width: 600px) {
  .cards {
    grid-template-columns: 1fr 1fr;
  }
}
```

Các quy tắc bên trong chỉ áp dụng khi trang rộng **từ 600px trở lên**. Cách làm thuận tay: viết kiểu cho điện thoại trước, không cần điều kiện gì, rồi thêm media query cho màn hình rộng dần. Cách này gọi là **mobile-first**.

## 4. Thẻ viewport

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Thiếu dòng này trong `<head>`, điện thoại coi như trang rộng khoảng 980px rồi thu nhỏ lại, chữ bé tí và media query không chạy như ý. Từ bài này, trang nào cũng có nó.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.html`

Trang có một thanh đầu trang và bốn thẻ món. Tôi muốn: điện thoại một cột, máy tính bảng hai cột, máy tính bốn cột.

```html
<header class="top">
  <strong>Quán Nắng</strong>
  <nav class="links">
    <a href="#menu">Menu</a>
    <a href="#booking">Đặt bàn</a>
  </nav>
</header>

<main>
  <h1 id="menu">Menu</h1>
  <div class="cards">
    <article class="card">Trà</article>
    <article class="card">Cà phê</article>
    <article class="card">Nước cam</article>
    <article class="card">Sữa chua</article>
  </div>
</main>
```

Thanh đầu trang chỉ có một hàng nên dùng Flexbox:

```css
.top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  background: #fdf1e6;
}

.links {
  display: flex;
  gap: 16px;
}
```

`.top` có hai con trực tiếp: tên quán và `<nav>`. `space-between` đẩy chúng ra hai mép. Hai link nằm trong `<nav>` là *cháu* của `.top`, nên `.links` phải tự là một flex nữa.

Các thẻ món dùng Grid, viết cho điện thoại trước:

```css
.cards {
  display: grid;
  grid-template-columns: 1fr;
  gap: 12px;
}
```

Rồi thêm cột khi đủ rộng:

```css
@media (min-width: 600px) {
  .cards {
    grid-template-columns: 1fr 1fr;
  }
}

@media (min-width: 900px) {
  .cards {
    grid-template-columns: repeat(4, 1fr);
  }
}
```

Mở trang, bấm F12 và biểu tượng điện thoại (Responsive Design Mode, Device Toolbar), rồi kéo bề rộng:

| Bề rộng trang | Số cột |
|---|---|
| 360 | 1 |
| 599 | 1 |
| 600 | 2 |
| 899 | 2 |
| 900 | 4 |

Ở 900px cả hai media query cùng đúng. Chúng ngang nhau về độ cụ thể, nên cái viết sau thắng (bài 002).

## Cùng làm (We Do): bài viết và cột phụ

Điện thoại: cột phụ nằm dưới bài. Từ 700px: bài bên trái chiếm phần còn lại, cột phụ bên phải rộng 200px. Điền chỗ trống:

```html
<div class="page">
  <main>Bài viết</main>
  <aside>Bài liên quan</aside>
</div>
```

```css
.page {
  display: ____;
  gap: 20px;
}

@media (____: 700px) {
  .page {
    grid-template-columns: ____ ____;
  }
}
```

Gợi ý: đặt `display` lên hộp nào thì hai phần này được xếp?

Đáp án (`we_do.css`): `grid`, `min-width`, `1fr`, `200px`. Trang rộng 1000px thì bài viết rộng 1000 − 200 − 20 = 780px.

## Tự làm (You Do)

1. Trong `demo.css`, đổi `space-between` thành `center`, rồi `flex-start`. Đoán trước khi tải lại.
2. Thêm một mốc nữa: từ 1200px, khoảng cách giữa các thẻ là 24px.
3. Làm thư viện sáu ảnh tự chia cột, mỗi ảnh rộng ít nhất 150px, **không** dùng media query. Dùng dòng này:

   ```css
   grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
   ```

   Nó có nghĩa là "nhét được bao nhiêu cột từ 150px trở lên thì nhét". Tính trên giấy số cột khi trang rộng 320px và 640px, với `gap: 10px`. Đáp án: `you_do.html`, ra 2 và 4 cột.

# Lỗi hay gặp

## 1. Đặt `display: flex` lên con thay vì cha

```html
<style>
  .item { display: flex; }
</style>
```

```html
<div class="row">
  <div class="item">Trà</div>
  <div class="item">Cà phê</div>
</div>
```

Hai món vẫn xếp dọc. Vì sao: `flex` xếp các con *của* `.item`, mà `.item` chỉ có chữ. Cách sửa: `.row { display: flex; }`.

## 2. Trang cuộn ngang trên điện thoại

```css
.banner { width: 900px; background: #fdf1e6; }
```

Trên màn hình 360px, trang rộng tới 900px. Vì sao: `width` cứng không co lại. Cách sửa: `max-width: 900px`, tức là rộng tối đa 900, màn hình nhỏ thì tự co. Tìm thủ phạm bằng cách Inspect rồi rê qua từng phần tử, xem cái nào thò ra ngoài.

## 3. Media query viết trước quy tắc gốc

```css
@media (min-width: 600px) {
  .cards { grid-template-columns: 1fr 1fr; }
}
.cards { display: grid; grid-template-columns: 1fr; }
```

Trang rộng 800px vẫn một cột. Vì sao: media query không làm quy tắc cụ thể hơn; hai quy tắc ngang nhau và cái viết sau thắng. Cách sửa: để media query **dưới** quy tắc gốc.

## 4. Quên thẻ viewport

Kéo hẹp cửa sổ trên máy tính thì đúng, mở bằng điện thoại thật lại nhỏ xíu. Cách sửa: thêm thẻ ở mục 4.

# Tóm tắt

- `display: flex` hoặc `grid` đặt lên cha, xếp các con trực tiếp.
- Flexbox cho một hàng: `justify-content` (ngang), `align-items` (dọc), `gap`.
- Grid cho nhiều cột: `grid-template-columns`, `fr`.
- Viết cho điện thoại trước, thêm `@media (min-width: …)` ở dưới.
- Có thẻ viewport; tránh `width` cứng lớn, dùng `max-width`.

Bài tiếp theo: `004-mini-project-profile-page` — ghép HTML và CSS thành một trang hoàn chỉnh.
