---
title: "Mini-project: Todo bằng DOM"
track: react/core
level: L0
prereqs:
  - tracks/react/core/L0-beginner/005-dom-basics
  - tracks/react/core/L0-beginner/006-dom-events
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting
  - https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceChildren  # thay toàn bộ con
  - https://react.dev/learn/reacting-to-input-with-state  # mô tả giao diện theo trạng thái
  - https://react.dev/learn/preserving-and-resetting-state  # React giữ phần tử giữa các lần render
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Làm ứng dụng Todo thêm, đánh dấu xong, xóa, đếm việc còn lại, không dùng thư viện.
- Giữ dữ liệu trong một mảng và vẽ lại trang từ mảng đó.
- Chỉ ra lỗi khi dữ liệu nằm ở hai nơi.
- Nêu hai việc khó của cách làm này mà React sẽ lo thay.

# Giải thích

Bài này ghép bài 005 và 006 thành ứng dụng đầu tiên. Phần khó nằm ở câu hỏi: **dữ liệu nằm ở đâu?**

## 1. Hai nơi giữ dữ liệu thì sớm muộn cũng lệch

Cách nghĩ đầu tiên của nhiều người: bấm Thêm thì tạo một `<li>`, bấm Xóa thì bỏ `<li>` đó. Danh sách trên trang *chính là* dữ liệu. Rồi thêm dòng "Còn 2 việc", và bây giờ có hai nơi biết số việc: danh sách `<li>` và dòng chữ. Mỗi hành động phải nhớ sửa cả hai.

## 2. Một nguồn dữ liệu, một hàm vẽ

Cách bền hơn gồm hai phần:

- **State** (trạng thái): dữ liệu của ứng dụng, ở đây là một mảng object `tasks`.
- **`render()`**: đọc state và vẽ lại toàn bộ phần thay đổi được.

Mọi hành động đi theo một đường: sự kiện → đổi state → `render()`. Không hàm nào khác được sửa danh sách trên trang.

## Yêu cầu

- [ ] Thêm việc bằng nút hoặc phím Enter; chữ trống thì bỏ qua.
- [ ] Đánh dấu xong bằng checkbox; việc xong thì gạch ngang.
- [ ] Xóa từng việc.
- [ ] Dòng "Còn … việc" luôn đúng.
- [ ] Chữ người dùng gõ chỉ hiện như chữ, không chạy như HTML.

# Ví dụ

## Ví dụ mẫu (I Do): `todo.html` và `todo.js`

Phần khung của trang có form, dòng đếm và danh sách trống:

```html
<main>
  <h1>Việc cần làm</h1>
  <form id="add-form">
    <label for="new-task">Việc mới</label>
    <input id="new-task" autocomplete="off">
    <button>Thêm</button>
  </form>
  <p id="left" role="status"></p>
  <ul id="tasks"></ul>
</main>
```

**State trước.** Mỗi việc là `{ id, text, done }`. Cần `id` vì hai việc có thể trùng chữ. Ba hành động đều kết thúc bằng `render()`:

```js
let tasks = [];
let nextId = 1;
```

```js
function addTask(text) {
  tasks = [...tasks, { id: nextId, text, done: false }];
  nextId += 1;
  render();
}

function toggleTask(id) {
  tasks = tasks.map((task) => (task.id === id ? { ...task, done: !task.done } : task));
  render();
}

function removeTask(id) {
  tasks = tasks.filter((task) => task.id !== id);
  render();
}
```

Tôi tạo mảng mới bằng spread, `map`, `filter` như bài `nodejs/javascript#019`, không sửa mảng cũ. React cũng cần thói quen này.

**Vẽ một việc.** `createItem` biến một object thành một `<li>`:

```js
function createItem(task) {
  const item = document.createElement("li");

  const label = document.createElement("label");
  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  checkbox.checked = task.done;
  checkbox.addEventListener("change", () => toggleTask(task.id));
  label.append(checkbox, ` ${task.text}`);
  label.classList.toggle("done", task.done);

  const removeButton = document.createElement("button");
  removeButton.type = "button";
  removeButton.textContent = "Xóa";
  removeButton.setAttribute("aria-label", `Xóa ${task.text}`);
  removeButton.addEventListener("click", () => removeTask(task.id));

  item.append(label, removeButton);
  return item;
}
```

- Hàm trong `addEventListener` nhớ `task.id` của đúng dòng nó thuộc về.
- `aria-label` cho máy đọc màn hình biết nút xóa việc nào; nếu không, nó chỉ nghe "Xóa, Xóa, Xóa".
- Chữ được `append` dưới dạng chuỗi nên không chạy như HTML.

**Vẽ tất cả.**

```js
function render() {
  list.replaceChildren(...tasks.map(createItem));
  left.textContent = `Còn ${tasks.filter((task) => !task.done).length} việc`;
}
```

`replaceChildren` bỏ hết con cũ, đặt con mới. Số việc còn lại được **tính** từ `tasks`, không lưu riêng, nên không thể lệch.

**Nối form:**

```js
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = input.value.trim();
  if (text === "") return;
  addTask(text);
  input.value = "";
});

render();
```

Lệnh `render()` cuối cùng vẽ trang lần đầu, để có "Còn 0 việc".

Thử: thêm "Học HTML", "Học CSS" → Còn 2 việc. Đánh dấu "Học HTML" → gạch ngang, Còn 1 việc. Xóa "Học HTML" → vẫn Còn 1 việc.

## Cái giá của cách này

Làm thử: thêm một việc, dùng phím Tab tới checkbox, bấm Space. Checkbox được đánh dấu. Bấm Space lần nữa để bỏ đánh dấu thì không có gì xảy ra: **con trỏ bàn phím không còn ở checkbox**.

Vì sao: `render()` vứt mọi `<li>` cũ và tạo cái mới. Checkbox bạn đang đứng không còn nữa. Người dùng chuột không thấy gì, người dùng bàn phím thì khổ. Danh sách nghìn dòng còn thêm chậm.

Tới đây có hai lựa chọn, đều khó:

1. Vẽ lại hết: code dễ, nhưng mất con trỏ, mất chữ đang gõ dở trong dòng, tốn công vẽ.
2. Chỉ sửa chỗ thay đổi: trang mượt, nhưng mỗi hành động phải biết sửa những đâu, và quên một chỗ là lệch.

**React** cho bạn viết theo cách 1, rồi tự tìm ra và chỉ sửa chỗ khác nhau như cách 2. Đó là lý do có bài 008.

## Cùng làm (We Do): tìm chỗ lệch

`wrong_two_places.js` giữ dữ liệu ở hai nơi:

```js
const removeButton = document.createElement("button");
removeButton.type = "button";
removeButton.textContent = "Xóa";
removeButton.addEventListener("click", () => {
  item.remove();
});
item.append(removeButton);
list.append(item);

count += 1;
left.textContent = `Còn ${count} việc`;
```

1. Thêm hai việc, xóa một. Danh sách còn mấy dòng? ____ Trang ghi "Còn ____ việc".
2. Hàm xóa quên việc gì? ____
3. Bạn sửa bằng hai dòng trong hàm xóa. Sau đó thêm tính năng "đánh dấu xong". Phải nhớ sửa thêm ở đâu? ____
4. Với `todo.js`, thêm tính năng mới thì dòng đếm phải sửa ở đâu? ____

Gợi ý: đếm xem mỗi bản có bao nhiêu chỗ ghi vào `left.textContent`.

Đáp án: (1) Một dòng; "Còn 2 việc". (2) Giảm `count` và ghi lại dòng đếm. (3) Trong hàm đánh dấu, cả lúc bật lẫn lúc tắt, và trong hàm xóa, vì xóa một việc *đã xong* thì không được trừ. (4) Không phải sửa: `render()` tính lại từ `tasks`.

## Tự làm (You Do)

1. **Gõ lại** `todo.js` mà không nhìn, theo thứ tự: state, `render`, `createItem`, form. Kẹt thì mở ra xem phần đó.
2. **Thêm nút** "Ẩn việc đã xong"; bấm lần nữa thì hiện lại, chữ trên nút đổi theo. Thêm một biến state, đừng xóa việc khỏi `tasks`. Đáp án: `you_do_filter.js`.
3. **Thêm nút** "Xóa hết việc đã xong". Cần mấy dòng?
4. **Viết ra** ba câu: phần nào của bài này dễ, phần nào phải nhớ bằng đầu, phần nào người dùng bàn phím thấy khó chịu. Đọc lại sau khi học bài 010.

# Lỗi hay gặp

## 1. Đổi state mà quên `render()`

Bấm Xóa không thấy gì, tới lúc thêm việc khác thì dòng kia mới biến mất. Vì sao: mảng đã đổi, trang chưa vẽ lại. Cách sửa: mọi hàm đổi `tasks` đều kết thúc bằng `render()`.

## 2. Lưu thứ tính ra được

Giữ thêm biến `leftCount` bên cạnh `tasks` là quay về hai nơi giữ dữ liệu. Cách sửa: tính bằng `filter(...).length` lúc vẽ.

## 3. Dùng chữ hoặc vị trí để nhận ra một việc

Xóa theo `task.text` thì hai việc "Mua sữa" cùng bay. Xóa theo vị trí thì vị trí đổi sau mỗi lần xóa. Cách sửa: `id`, và không dùng lại `id` cũ.

## 4. `render()` không xóa cái cũ

Viết `list.append(...)` trong `render()` mà không dọn trước thì mỗi lần bấm, danh sách dài gấp đôi. Cách sửa: `replaceChildren`.

# Tóm tắt

- State là nơi duy nhất giữ dữ liệu; trang chỉ là hình vẽ của state.
- Sự kiện → đổi state → `render()`.
- Thứ tính ra được thì tính, đừng lưu.
- Vẽ lại hết thì đơn giản nhưng mất con trỏ và tốn công; sửa từng chỗ thì mượt nhưng dễ lệch. React sinh ra để gỡ chỗ này.

Bài tiếp theo: `008-jsx-and-components` — viết giao diện bằng React. Cần học `nodejs/javascript` L2 trước.
