title: Map, Set và WeakMap
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng `Map` cho bảng tra, `Set` cho tập giá trị không trùng.
2. Chọn giữa object và `Map`, giữa mảng và `Set`, và nêu lý do.
3. Giải thích vì sao hai object trông giống nhau lại là hai khóa khác nhau.
4. Nói được `WeakMap` dành cho tình huống nào.

# Giải thích

Bài 015 dùng object làm bảng tra: `scores['Lan']`. Cách này ổn khi các khóa biết trước. Với khóa bất kỳ đến từ dữ liệu, object có vài điểm vướng:

- Khóa luôn bị đổi thành **chuỗi**, nên `1` và `'1'` là một.
- Object có sẵn các tên kế thừa như `constructor` (bài 023).
- Không có cách nhanh để hỏi "có bao nhiêu khóa?".

**`Map`** là bảng tra đúng nghĩa: khóa kiểu gì cũng được, nhớ thứ tự thêm vào, có `size`. **`Set`** chỉ giữ giá trị, mỗi giá trị một lần.

| Cần | Dùng |
|---|---|
| bản ghi có trường cố định (`name`, `price`) | object |
| tra theo khóa bất kỳ, thêm bớt liên tục | `Map` |
| danh sách có thứ tự, được trùng | mảng |
| "đã gặp chưa?", bỏ trùng | `Set` |

`set.has(x)` nhanh như nhau dù có 10 hay một triệu phần tử. `array.includes(x)` phải dò từng cái (`dsa/core#018`).

# Ví dụ

## Ví dụ mẫu (I Do)

### Tồn kho và khách ghé thăm

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

- `get` với khóa không có trả về `undefined`; dùng `has` khi cần phân biệt "không có" với "có nhưng bằng `undefined`".
- Lặp một `Map` cho từng cặp `[khóa, giá trị]`, theo thứ tự thêm vào.
- `'Lan'` thêm hai lần vẫn chỉ có một.

### Khóa của object và khóa của Map

@@code map_vs_object.mjs

Kết quả của `map_vs_object.mjs`:

@@out map_vs_object.mjs

Khóa là object được so theo **danh tính**: phải đúng object đó, không phải object giống nó.

### Phép toán tập hợp

@@code set_operations.mjs

Kết quả của `set_operations.mjs`:

@@out set_operations.mjs

Các phương thức này có từ Node.js 22. Trên bản cũ hơn, viết giao là `[...a].filter((x) => b.has(x))`.

### WeakMap: ghi chú gắn vào object

@@code weak_map.mjs

Kết quả của `weak_map.mjs`:

@@out weak_map.mjs

`WeakMap` cho gắn thêm dữ liệu vào một object **không phải của mình** mà không sửa nó. Khi không còn ai dùng object, mục tương ứng cũng được dọn khỏi bộ nhớ. Với `Map` thường, `Map` giữ object lại mãi và gây rò rỉ. Đổi lại, `WeakMap` không lặp được và không có `size`. Bạn sẽ
ít khi cần tới nó.

## Cùng làm (We Do): đếm từ

```js
function countWords(text) {
  const counts = new Map();
  for (const word of text.toLowerCase().split(' ')) {
    counts.set(word, (____ ?? ____) + 1);
  }
  return counts;
}
```

Gợi ý: lần đầu gặp một từ, `get` trả về gì? Cộng 1 vào đó ra bao nhiêu?

Đáp án (`we_do.mjs`): không có `?? 0` thì `undefined + 1` ra `NaN`.

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `unique(items)`: bỏ phần tử trùng, giữ thứ tự xuất hiện đầu tiên. Viết được trong một dòng.
2. `firstRepeated(items)`: phần tử đầu tiên xuất hiện lần thứ hai.
3. `groupBy(items, getKey)`: trả về `Map` từ khóa sang mảng phần tử. `Map.groupBy` có sẵn việc này; hãy tự viết để hiểu.
4. `RecentCache(capacity)`: đầy thì bỏ mục lâu nhất chưa dùng. Gợi ý: `Map` nhớ thứ tự thêm, nên xóa rồi thêm lại là đưa về cuối.

@@code you_do.mjs

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Viết `map.color = 'red'`.** Đó là thêm thuộc tính vào object `Map`, không phải thêm mục. Dùng `set` và `get`.
2. **Tra bằng một object mới giống object cũ.** Kết quả là `undefined`. Dùng `id` làm khóa, hoặc giữ lại đúng tham chiếu.
3. **Chuyển thẳng `Map` sang JSON.** Ra `{}`. Đổi qua `Object.fromEntries(map)` hoặc `[...map]` trước.
4. **Bỏ trùng mảng con hoặc object bằng `Set`.** Chúng khác địa chỉ nên đều được giữ. Đổi sang một khóa chuỗi trước.

# Tóm tắt

- `Map`: khóa bất kỳ, có thứ tự, có `size`.
- `Set`: mỗi giá trị một lần, hỏi "có chưa" rất nhanh.
- Object vẫn hợp nhất cho bản ghi có trường cố định.
- Khóa là object thì so theo danh tính.
- `WeakMap` gắn dữ liệu phụ mà không giữ object sống mãi.

Bài tiếp theo: `035-iterators-generators`, vì sao `for...of` chạy được trên mảng, `Map` và `Set`.
=====QUIZ
# Quiz: Map và Set

Trả lời mà không mở lại bài.

1. Nêu hai điểm `Map` hơn object khi làm bảng tra.
2. Chọn cấu trúc: (a) thông tin một sản phẩm; (b) số lần đăng nhập theo `userId`; (c) các email đã gửi, để không gửi lại.
3. Đoán kết quả:

   ```js
   const m = new Map();
   m.set('1', 'a');
   m.set(1, 'b');
   console.log(m.size, m.get('1'));
   ```

4. Viết một biểu thức cho biết mảng `ids` có phần tử trùng hay không.
5. `counts.set(word, counts.get(word) + 1)` cho `NaN`. Sửa.
6. `map.get({ id: 5 })` trả về `undefined` dù đã `set({ id: 5 }, ...)`. Vì sao?
7. API trả về `{}` khi bạn gửi `JSON.stringify(map)`. Sửa thế nào?
8. Khi nào `WeakMap` tốt hơn `Map`?

<details><summary>Đáp án gợi ý</summary>

1. Khóa kiểu bất kỳ; có `size`; không có khóa kế thừa; giữ thứ tự thêm.
2. (a) object; (b) `Map`; (c) `Set`.
3. `2 a`.
4. `new Set(ids).size !== ids.length`.
5. `(counts.get(word) ?? 0) + 1`.
6. Hai object khác nhau; `Map` so theo danh tính.
7. `JSON.stringify(Object.fromEntries(map))` khi khóa là chuỗi, hoặc `[...map]`.
8. Khi gắn dữ liệu vào object mà vòng đời do nơi khác quản lý, để không giữ nó lại trong bộ nhớ.

</details>
