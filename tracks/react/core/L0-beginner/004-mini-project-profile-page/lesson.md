---
title: "Mini-project: trang giới thiệu bản thân"
track: react/core
level: L0
prereqs:
  - tracks/react/core/L0-beginner/001-html-basics
  - tracks/react/core/L0-beginner/002-css-basics
  - tracks/react/core/L0-beginner/003-css-layout
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML  # nhãn, alt, thứ tự tiêu đề
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name  # description
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đi từ một bản vẽ tay tới trang web có HTML và CSS tách riêng.
- Làm một trang xem tốt ở 360px và 1100px.
- Viết form liên hệ có nhãn, có kiểm tra bắt buộc.
- Tự chấm trang bằng danh sách yêu cầu và `run.sh`.

# Giải thích

Bài này không có thẻ hay thuộc tính CSS nào quan trọng mới. Cái mới là **thứ tự làm việc**. Người mới hay viết HTML và CSS cùng lúc, chỉnh màu trước khi có đủ nội dung, rồi làm lại nhiều lần.

## Bốn bước

1. **Vẽ tay** hai khung: điện thoại và máy tính. Chỉ cần các hình chữ nhật có ghi chữ.
2. **HTML** cho đủ nội dung, chưa có CSS. Đọc từ trên xuống mà vẫn hiểu là đạt.
3. **CSS cho điện thoại**: phông, màu, khoảng cách, tất cả một cột.
4. **Media query** cho máy tính: chia cột.

## Yêu cầu

- [ ] `<html lang>`, `<title>`, thẻ viewport.
- [ ] Một `<h1>`, một `<main>`; `<h2>` cho từng phần.
- [ ] Ảnh có `alt`.
- [ ] Ít nhất hai dự án hoặc sở thích, đặt trong thẻ.
- [ ] Form liên hệ: mỗi ô có nhãn và `name`.
- [ ] Rộng 360px không cuộn ngang; máy tính có chỗ chia hai cột bằng Grid.

Form này chưa gửi đi đâu, vì gửi cần một máy chủ. Bấm Gửi thì trang tải lại; bài 006 sẽ xử lý chỗ đó.

Trang đưa lên mạng thì ai cũng xem được. Đừng ghi số điện thoại, địa chỉ nhà hay ngày sinh.

# Ví dụ

## Ví dụ mẫu (I Do): trang của Lan, `site/`

**Bước 1, bản vẽ.** Tôi vẽ hai khung:

```text
 điện thoại            máy tính
┌───────────┐   ┌─────────────────────┐
│ tên  menu │   │ tên            menu │
│ [ảnh]     │   │ [ảnh] Chào, mình là │
│ Chào...   │   │ [dự án 1] [dự án 2] │
│ [dự án 1] │   │ form                │
│ [dự án 2] │   └─────────────────────┘
│ form      │
└───────────┘
```

Chỉ có hai chỗ khác nhau: phần giới thiệu và phần dự án. Vậy media query cũng chỉ cần hai quy tắc.

**Bước 2, HTML.** Phần `<main>` trong `site/index.html`:

```html
<main>
  <section class="intro">
    <img src="avatar.svg" alt="Ảnh vẽ chân dung Lan, tóc ngắn" width="160" height="160">
    <div>
      <h1>Chào, mình là Lan</h1>
      <p>Mình đang học làm web và viết lại những gì học được mỗi tuần.</p>
    </div>
  </section>

  <h2 id="du-an">Dự án</h2>
  <div class="projects">
    <article class="card">
      <h3>Đổi nhiệt độ</h3>
      <p>Chương trình Python đổi độ C sang độ F.</p>
    </article>
    <article class="card">
      <h3>Menu Quán Nắng</h3>
      <p>Trang menu đầu tiên, viết bằng HTML và CSS.</p>
    </article>
  </div>

  <h2 id="lien-he">Liên hệ</h2>
  <form class="contact">
    <label for="email">Email của bạn</label>
    <input id="email" name="email" type="email" autocomplete="email" required>

    <label for="loi-nhan">Lời nhắn</label>
    <textarea id="loi-nhan" name="loi-nhan" rows="4" required></textarea>

    <button>Gửi</button>
  </form>
</main>
```

- Ảnh và lời chào là hai con trực tiếp của `.intro`, để sau này chia cột được. Vì vậy `<h1>` và `<p>` phải nằm chung trong một `<div>`.
- Mỗi dự án là `<article>` có `<h3>`, vì nó nằm trong phần `<h2>` "Dự án".
- `autocomplete="email"` cho phép trình duyệt gợi ý email đã lưu.

**Bước 3, CSS cho điện thoại.** Những dòng quyết định bố cục trong `site/style.css`:

```css
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 16px;
}

.intro,
.projects {
  display: grid;
  gap: 16px;
}
```

`max-width` giữ dòng chữ không quá dài trên màn hình lớn, `margin: 0 auto` đưa khối vào giữa. `.intro, .projects` là hai selector dùng chung một quy tắc, ngăn bằng dấu phẩy. Hai hộp này đã là grid, nhưng chưa ghi cột nên vẫn một cột.

**Bước 4, máy tính.**

```css
@media (min-width: 700px) {
  .intro {
    grid-template-columns: 160px 1fr;
    align-items: center;
  }

  .projects {
    grid-template-columns: 1fr 1fr;
  }
}
```

Hai hộp, hai quy tắc, đúng như bản vẽ.

**Kiểm tra.** `bash run.sh` mở trang bằng trình duyệt ở hai bề rộng và xem từng yêu cầu đếm được. Trang đẹp hay không thì nó không biết.

## Cùng làm (We Do): chấm trang của Minh

Minh gửi `site_unfinished/index.html`:

```html
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Trang của Minh</title>
  <style>
    .wide { width: 700px; }
  </style>
</head>
<body>
  <h1>Minh</h1>
  <h1>Dự án</h1>
  <p class="wide">Mình thích chụp ảnh.</p>
  <form>
    <input name="email" placeholder="Email">
    <button>Gửi</button>
  </form>
</body>
</html>
```

Tìm bảy lỗi so với danh sách yêu cầu, rồi điền cách sửa:

1. Thẻ `<html>` thiếu ____.
2. `<head>` thiếu ____.
3. Có hai ____; "Dự án" phải là ____.
4. Không có ____ bọc nội dung chính.
5. Ô email chỉ có `placeholder`, thiếu ____.
6. Trên điện thoại ____, vì ____; đổi thành ____.
7. Trên máy tính chưa có chỗ nào ____.

Gợi ý: `placeholder` là chữ mờ trong ô, biến mất khi gõ. Lúc đó người dùng còn biết ô để làm gì không?

Đáp án: (1) `lang="vi"`. (2) Thẻ viewport. (3) `<h1>`; `<h2>`. (4) `<main>`. (5) `<label for>` và `id`. (6) Cuộn ngang; `width: 700px`; `max-width: 700px`. (7) Chia cột bằng Grid. `run.sh` cũng đếm ra đúng bảy lỗi này.

## Tự làm (You Do)

1. **Vẽ** hai khung cho trang của bạn. Khoanh những chỗ khác nhau.
2. **Viết** trang theo bốn bước. Sau bước 2, mở trang chưa có CSS và đọc thử.
3. **Kiểm tra** với đường dẫn tới thư mục của bạn. Cần Python 3 và Chrome hoặc Chromium:

   ```bash
   bash run.sh ~/trang-cua-toi
   ```

4. **Dùng bàn phím.** Bấm Tab đi qua link, ô nhập, nút. Có chỗ nào không tới được, hoặc không biết mình đang ở đâu không?
5. **Đưa lên GitHub** nếu bạn đã học `git/core`, bài 005 và 006.

# Lỗi hay gặp

## 1. Làm máy tính trước, điện thoại sau

Trang đẹp ở 1100px, thu nhỏ thì chữ chồng lên nhau, phải viết thêm nhiều quy tắc để gỡ. Cách sửa: bắt đầu từ một cột; màn hình rộng chỉ thêm cột.

## 2. Tách nhầm con của grid

Bỏ `<div>` bọc `<h1>` và `<p>` trong `.intro`: grid có ba con, ảnh vào cột 1, tiêu đề vào cột 2, đoạn văn rơi xuống hàng hai dưới ảnh. Cách sửa: bọc những thứ đi cùng nhau vào một hộp.

## 3. Dùng `placeholder` thay cho nhãn

Gõ một chữ là mất gợi ý, và chữ mờ khó đọc. Cách sửa: luôn có `<label>`; `placeholder` chỉ để cho ví dụ.

## 4. Chữ nhạt trên nền nhạt

Xám nhạt trên trắng nhìn "sang" trên màn hình tốt, ngoài nắng thì không đọc được. Cách sửa: trong khung Styles, bấm vào ô màu; Chrome hiện tỉ lệ tương phản. Chữ thường nên đạt ít nhất 4,5.

# Tóm tắt

- Thứ tự: vẽ, HTML đủ nội dung, CSS một cột, rồi media query.
- Bản vẽ cho biết media query cần sửa những gì.
- Những thứ đi cùng nhau thì bọc chung một hộp.
- Kiểm tra ở 360px, ở màn hình lớn, và chỉ bằng bàn phím.

Bài tiếp theo: `005-dom-basics` — dùng JavaScript thay đổi trang. Cần học `nodejs/javascript` tới bài 015 trước.
