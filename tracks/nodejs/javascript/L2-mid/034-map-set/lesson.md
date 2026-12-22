---
title: "Map, Set và WeakMap"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/026-es-modules
status: verified
scene3d: null
sources:
  - https://javascript.info/map-set
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap
video:
  youtube: null
  tiktok: null
---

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

```javascript
const stock = new Map([
  ['trà', 5],
  ['bánh', 2],
]);

stock.set('sữa', 8);
stock.set('trà', stock.get('trà') - 1);

console.log(stock.get('trà'), stock.get('kẹo'), stock.has('kẹo'), stock.size);
for (const [name, quantity] of stock) {
  console.log(`${name}: ${quantity}`);
}

const visitors = new Set(['Lan', 'Minh', 'Lan']);
visitors.add('Hoa');
console.log(visitors.size, visitors.has('Minh'), [...visitors]);
```

Kết quả của `demo.mjs`:

```
4 undefined false 3
trà: 4
bánh: 2
sữa: 8
3 true [ 'Lan', 'Minh', 'Hoa' ]
```

- `get` với khóa không có trả về `undefined`; dùng `has` khi cần phân biệt "không có" với "có nhưng bằng `undefined`".
- Lặp một `Map` cho từng cặp `[khóa, giá trị]`, theo thứ tự thêm vào.
- `'Lan'` thêm hai lần vẫn chỉ có một.

### Khóa của object và khóa của Map

```javascript
const byObject = {};
byObject[1] = 'number key';
byObject['1'] = 'string key';
console.log('object keys:', Object.keys(byObject), "| 'constructor' in {}:", 'constructor' in byObject);

const byMap = new Map();
byMap.set(1, 'number key').set('1', 'string key');
const lan = { name: 'Lan' };
byMap.set(lan, 'object key');
console.log('map size:', byMap.size, '|', byMap.get(1), '|', byMap.get(lan));
```

Kết quả của `map_vs_object.mjs`:

```
object keys: [ '1' ] | 'constructor' in {}: true
map size: 3 | number key | object key
```

Khóa là object được so theo **danh tính**: phải đúng object đó, không phải object giống nó.

### Phép toán tập hợp

```javascript
const frontEnd = new Set(['Lan', 'Minh']);
const backEnd = new Set(['Minh', 'Hoa']);

console.log('both:  ', [...frontEnd.intersection(backEnd)]);
console.log('any:   ', [...frontEnd.union(backEnd)]);
console.log('only 1:', [...frontEnd.difference(backEnd)]);
```

Kết quả của `set_operations.mjs`:

```
both:   [ 'Minh' ]
any:    [ 'Lan', 'Minh', 'Hoa' ]
only 1: [ 'Lan' ]
```

Các phương thức này có từ Node.js 22. Trên bản cũ hơn, viết giao là `[...a].filter((x) => b.has(x))`.

### WeakMap: ghi chú gắn vào object

```javascript
const notes = new WeakMap();

function addNote(user, text) {
  notes.set(user, text);
}

const lan = { name: 'Lan' };
addNote(lan, 'khách quen');
console.log(notes.get(lan), notes.has({ name: 'Lan' }), Object.keys(lan));
console.log('cannot be listed:', notes.size, typeof notes.forEach);
```

Kết quả của `weak_map.mjs`:

```
khách quen false [ 'name' ]
cannot be listed: undefined undefined
```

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

```javascript
function countWords(text) {
  const counts = new Map();
  for (const word of text.toLowerCase().split(' ')) {
    counts.set(word, (counts.get(word) ?? 0) + 1);
  }
  return counts;
}

console.log(countWords('Một hai một ba hai một'));
```

```
Map(3) { 'một' => 3, 'hai' => 2, 'ba' => 1 }
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `unique(items)`: bỏ phần tử trùng, giữ thứ tự xuất hiện đầu tiên. Viết được trong một dòng.
2. `firstRepeated(items)`: phần tử đầu tiên xuất hiện lần thứ hai.
3. `groupBy(items, getKey)`: trả về `Map` từ khóa sang mảng phần tử. `Map.groupBy` có sẵn việc này; hãy tự viết để hiểu.
4. `RecentCache(capacity)`: đầy thì bỏ mục lâu nhất chưa dùng. Gợi ý: `Map` nhớ thứ tự thêm, nên xóa rồi thêm lại là đưa về cuối.

```javascript
// module: solutions for the exercises
export const unique = (items) => [...new Set(items)];

export function firstRepeated(items) {
  const seen = new Set();
  for (const item of items) {
    if (seen.has(item)) {
      return item;
    }
    seen.add(item);
  }
  return undefined;
}

export function groupBy(items, getKey) {
  const groups = new Map();
  for (const item of items) {
    const key = getKey(item);
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(item);
  }
  return groups;
}

export class RecentCache {
  #capacity;
  #items = new Map();

  constructor(capacity) {
    this.#capacity = capacity;
  }

  get(key) {
    if (!this.#items.has(key)) {
      return undefined;
    }
    const value = this.#items.get(key);
    this.#items.delete(key);
    this.#items.set(key, value);
    return value;
  }

  set(key, value) {
    this.#items.delete(key);
    this.#items.set(key, value);
    if (this.#items.size > this.#capacity) {
      this.#items.delete(this.#items.keys().next().value);
    }
  }
}
```

# Lỗi hay gặp

```javascript
const map = new Map();
map.color = 'red';
console.log('property is not an entry:', map.size, map.get('color'));

map.set({ id: 1 }, 'Lan');
console.log('equal-looking object key:', map.get({ id: 1 }));

console.log('JSON of a map:', JSON.stringify(new Map([['a', 1]])));
console.log('via an object: ', JSON.stringify(Object.fromEntries(new Map([['a', 1]]))));

const points = new Set([[1, 2], [1, 2]]);
console.log('two equal arrays in a set:', points.size, '| as text:', new Set([[1, 2], [1, 2]].map(String)).size);
```

Kết quả của `misconceptions.mjs`:

```
property is not an entry: 0 undefined
equal-looking object key: undefined
JSON of a map: {}
via an object:  {"a":1}
two equal arrays in a set: 2 | as text: 1
```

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
