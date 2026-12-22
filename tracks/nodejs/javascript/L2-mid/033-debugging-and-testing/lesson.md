---
title: "Gỡ lỗi có phương pháp và test đầu tiên"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/026-es-modules
  - tracks/nodejs/javascript/L2-mid/027-error-handling
status: verified
scene3d: null
sources:
  - https://nodejs.org/learn/getting-started/debugging
  - https://nodejs.org/learn/test-runner/using-test-runner
  - https://nodejs.org/docs/latest-v22.x/api/test.html
  - https://nodejs.org/docs/latest-v22.x/api/assert.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc stack trace để tìm đúng dòng cần xem.
2. Dừng chương trình bằng breakpoint và xem giá trị biến từng bước.
3. Viết và chạy test bằng `node:test` và `node:assert/strict`.
4. Biến một bug vừa sửa thành một test, để nó không quay lại.

# Giải thích

Bài 027 dạy chương trình phản ứng với lỗi. Bài này nói về lỗi trong **code của bạn**: tìm ra, sửa, và giữ cho nó không quay lại.

## Quy trình bốn bước

1. **Tái hiện**: tìm đầu vào nhỏ nhất làm lộ lỗi.
2. **Khoanh vùng**: từ chỗ nào giá trị bắt đầu sai?
3. **Đặt giả thuyết và kiểm tra**: "tôi nghĩ `i` bắt đầu từ 1". Xem giá trị, đừng đoán rồi sửa bừa.
4. **Sửa và viết test** cho đúng đầu vào ở bước 1.

## Đọc stack trace

Dòng đầu là **cái gì** sai. Các dòng `at ...` là đường đi: trên cùng là nơi lỗi nổ ra, càng xuống càng gần nơi bắt đầu. Nơi nổ ra thường không phải nơi gây ra.

# Ví dụ

## Ví dụ mẫu (I Do)

### Từ stack trace tới nguyên nhân

```javascript
function formatPrice(product) {
  return product.price.toFixed(0);
}

function buildLabel(product) {
  return `${product.name}: ${formatPrice(product)}`;
}

function main() {
  return buildLabel({ name: 'Trà', prcie: 30000 });
}

try {
  main();
} catch (error) {
  const lines = error.stack.split('\n').slice(0, 4);
  console.log(lines.map((line) => line.replace(/\(.*\/(.*)\)/, '($1)')).join('\n'));
}
```

Kết quả của `stack_trace.mjs` (đã rút gọn đường dẫn):

```
TypeError: Cannot read properties of undefined (reading 'toFixed')
    at formatPrice (stack_trace.mjs:2:24)
    at buildLabel (stack_trace.mjs:6:30)
    at main (stack_trace.mjs:10:10)
```

Đọc từ trên xuống: `product.price` là `undefined`, trong `formatPrice`. Ai đưa `product` vào? `buildLabel`, rồi `main`. Tới `main` thì thấy gõ nhầm `prcie`. Sửa ở `main`, không phải thêm `if` trong `formatPrice`.

### Tìm lỗi sai kết quả bằng breakpoint

Không phải lỗi nào cũng có stack trace. `buggy.mjs` chạy bình thường nhưng cho kết quả sai, vì trung bình phải là 8:

```javascript
export function average(scores) {
  let total = 0;
  for (let i = 1; i < scores.length; i += 1) {
    total += scores[i];
  }
  return total / scores.length;
}

console.log(average([10, 8, 6]));
```

```
4.666666666666667
```

Cách xem từng bước trong VS Code:

1. Mở file, bấm vào lề trái cạnh số dòng của `total += scores[i];`. Một chấm đỏ hiện ra: đó là **breakpoint**.
2. Mở **Run and Debug**, chọn **Node.js**. Chương trình dừng ở dòng đó, **trước khi** chạy nó.
3. Nhìn ô **Variables**: `i` là 1 ngay ở lần dừng đầu tiên, `total` là 0. Phần tử `scores[0]` đã bị bỏ qua.

Các nút cần nhớ: **Step Over** chạy một dòng; **Step Into** đi vào hàm; **Continue** chạy tới breakpoint kế tiếp. Dòng lệnh `debugger;` trong code cũng tạo ra một điểm dừng khi có debugger. `nodejs/core#013` học kỹ hơn.

`console.log` vẫn hữu ích cho việc nhanh. Hãy in cả tên lẫn giá trị: `console.log({ i, total })`.

### Test đầu tiên

Bản đã sửa (`average.mjs`):

```javascript
// module: the fixed version, used by the tests
export function average(scores) {
  if (scores.length === 0) {
    throw new RangeError('average needs at least one score');
  }
  let total = 0;
  for (const score of scores) {
    total += score;
  }
  return total / scores.length;
}
```

Test (`average.test.mjs`):

```javascript
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { average } from './average.mjs';

test('average includes the first score', () => {
  assert.equal(average([10, 8, 6]), 8);
});

test('average of one score is that score', () => {
  assert.equal(average([7]), 7);
});

test('average rejects an empty list', () => {
  assert.throws(() => average([]), RangeError);
});
```

Chạy bằng `node --test`. Node.js tự tìm các file có tên dạng `*.test.mjs`. Mỗi test gồm một **câu mô tả** và phần kiểm tra. Test đầu tiên chính là bug vừa tìm được: nếu ai đó lại viết `i = 1`, nó báo ngay.

Khi test hỏng, thông báo cho biết chỗ khác nhau. `failing_output.mjs` in một thông báo như vậy:

```
Expected values to be strictly deep-equal:
+ actual - expected

  {
    name: 'Lan',
+   score: 5
-   score: 8
  }
```

Dòng có `+` là giá trị thật, dòng có `-` là giá trị mong đợi.

## Cùng làm (We Do): test theo bảng

`slugify('Hello World')` trả về `'hello-world'`. Nhiều trường hợp giống nhau thì gom vào một bảng:

```js
const cases = [
  ['Hello World', 'hello-world'],
  ['  many   spaces  ', ____],
  ['C++ & Java!', ____],
  ['', ____],
];

for (const [title, expected] of cases) {
  test(`slugify(${JSON.stringify(title)})`, () => {
    assert.____(slugify(title), ____);
  });
}
```

Gợi ý: nghĩ tới trường hợp **biên** trước: rỗng, toàn khoảng trắng, ký tự lạ ở đầu và cuối.

Đáp án (`slugify.test.mjs`):

```javascript
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { slugify } from './slugify.mjs';

const cases = [
  ['Hello World', 'hello-world'],
  ['  many   spaces  ', 'many-spaces'],
  ['C++ & Java!', 'c-java'],
  ['', ''],
];

for (const [title, expected] of cases) {
  test(`slugify(${JSON.stringify(title)})`, () => {
    assert.equal(slugify(title), expected);
  });
}
```

Hàm được test (`slugify.mjs`):

```javascript
// module: used in "we do"
export function slugify(title) {
  return title
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}
```

## Tự làm (You Do)

Viết **test trước**, xem nó hỏng, rồi mới viết hàm. Lời giải nằm trong `you_do.mjs` và `you_do.test.mjs`.

1. `parsePrice(text)`: `'30.000₫'` thành `30000`; chuỗi không phải giá thì ném `TypeError`.
2. `isExpired(coupon, now)`: mã giảm giá đã hết hạn chưa? Vì sao nên nhận `now` làm tham số thay vì tự gọi `new Date()`?

```javascript
import assert from 'node:assert/strict';
import { describe, test } from 'node:test';
import { isExpired, parsePrice } from './you_do.mjs';

describe('parsePrice', () => {
  test('reads Vietnamese prices', () => {
    assert.equal(parsePrice('30.000₫'), 30000);
    assert.equal(parsePrice(' 1.250.000 đ '), 1250000);
  });

  test('rejects anything else', () => {
    for (const text of ['', 'abc', '-5', '30k']) {
      assert.throws(() => parsePrice(text), TypeError, text);
    }
  });
});

test('isExpired takes the clock as a parameter', () => {
  const coupon = { expiresAt: new Date('2026-06-01T00:00:00Z') };
  assert.equal(isExpired(coupon, new Date('2026-05-31T23:59:59Z')), false);
  assert.equal(isExpired(coupon, new Date('2026-06-01T00:00:00Z')), true);
});
```

Bài 2: test không phụ thuộc vào ngày bạn chạy nó. Nguyên tắc chung: thời gian, số ngẫu nhiên và mạng nên được **đưa vào**.

# Lỗi hay gặp

```javascript
import looseAssert from 'node:assert';
import assert from 'node:assert/strict';

const outcome = (action) => {
  try {
    action();
    return 'passes';
  } catch (error) {
    return error.name;
  }
};

console.log("loose equal('8', 8):", outcome(() => looseAssert.equal('8', 8)));
console.log("strict equal('8', 8):", outcome(() => assert.equal('8', 8)));
console.log('equal on two arrays:', outcome(() => assert.equal([1], [1])));
console.log('deepEqual on two arrays:', outcome(() => assert.deepEqual([1], [1])));

const total = 0.1 + 0.2;
console.log('equal(0.1 + 0.2, 0.3):', outcome(() => assert.equal(total, 0.3)));
console.log('within a tolerance:', outcome(() => assert.ok(Math.abs(total - 0.3) < 1e-9)));
```

Kết quả của `misconceptions.mjs`:

```
loose equal('8', 8): passes
strict equal('8', 8): AssertionError
equal on two arrays: AssertionError
deepEqual on two arrays: passes
equal(0.1 + 0.2, 0.3): AssertionError
within a tolerance: passes
```

1. **Dùng `node:assert` thường.** `equal` của nó so bằng `==`, nên `'8'` bằng `8`. Luôn nhập từ `node:assert/strict`.
2. **So mảng hoặc object bằng `equal`.** Nó so địa chỉ. Dùng `deepEqual`.
3. **So số thập phân bằng `equal`.** Kiểm tra sai số nhỏ hơn một ngưỡng.
4. **Quên `await` trong test bất đồng bộ.** Test kết thúc trước khi kiểm tra xong, và có thể báo đạt. Viết `await assert.rejects(...)`.
5. **Sửa nhiều chỗ một lúc.** Không biết thay đổi nào có tác dụng. Đổi một thứ, chạy lại, rồi mới đổi tiếp.

# Tóm tắt

- Tái hiện, khoanh vùng, kiểm tra giả thuyết, sửa kèm test.
- Stack trace: trên cùng là nơi nổ ra; đi xuống để tìm nguyên nhân.
- Breakpoint cho thấy giá trị thật thay vì đoán.
- `node --test` với `node:test` và `node:assert/strict`.
- Mỗi bug sửa xong để lại một test.

Bài tiếp theo: `034-map-set`, hai cấu trúc thay cho object và mảng khi cần tra nhanh.
