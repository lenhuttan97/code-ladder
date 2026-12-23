title: Phạm vi và hoisting: tên biến sống ở đâu, từ lúc nào
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let  # temporal dead zone
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode

# Mục tiêu

Sau bài này, người học làm được:

1. Chỉ ra một biến dùng được ở những dòng nào, dựa vào scope khối, scope hàm và scope ngoài cùng.
2. Dự đoán kết quả khi hai biến trùng tên ở hai scope khác nhau.
3. Giải thích vì sao gọi `function` trước dòng khai báo thì được, còn dùng `let`, `const` trước thì lỗi.
4. Sửa lỗi `Cannot access ... before initialization`.

# Giải thích

Ở bài 009 và 013 bạn đã viết hàm, và hàm lồng trong hàm. Khi chương trình dài ra, câu hỏi hay gặp là: "ở dòng này, tên `price` trỏ tới cái nào?". Hai khái niệm trả lời câu hỏi đó: **scope** (ở đâu) và **hoisting** (từ lúc
nào).

## Scope: vùng nhìn thấy được

**Scope** là vùng code mà một tên có hiệu lực.

- **Scope khối**: biến `let`, `const` khai báo trong `{ ... }` chỉ sống trong khối đó.
- **Scope hàm**: tham số và biến khai báo trong hàm không nhìn thấy được từ bên ngoài.
- **Scope ngoài cùng của file**: khai báo ngoài mọi hàm, mọi nơi trong file đều thấy.

Khi gặp một tên, JavaScript tìm trong scope hiện tại, không có thì ra scope bao ngoài, cứ thế cho tới ngoài cùng. Giống như nhìn qua kính một chiều: bên trong nhìn ra được, bên ngoài không nhìn vào được.

## Hoisting: tên được đăng ký trước

Trước khi chạy một scope, JavaScript đăng ký mọi tên được khai báo trong đó. Mỗi loại khai báo khác nhau ở giá trị lúc mới đăng ký:

| Khai báo | Dùng trước dòng khai báo |
|---|---|
| `function f() {}` | chạy bình thường |
| `let`, `const`, `class` | `ReferenceError` |
| `var` | `undefined`, không báo lỗi |

Khoảng từ đầu scope tới dòng khai báo `let` hay `const` gọi là **temporal dead zone**: tên đã có, nhưng chưa được chạm vào.

# Ví dụ

## Ví dụ mẫu (I Do)

### Từng lớp scope

@@code demo.js

Kết quả của `demo.js`:

@@out demo.js

- Trong `if` thấy được cả `shop`, `quantity`, `price` lẫn `discount`: nhìn từ trong ra ngoài.
- Ra khỏi `if` thì `discount` không còn. `typeof` với một tên không tồn tại trả về `'undefined'` thay vì báo lỗi, nên ta dùng nó để kiểm tra.

### Dùng trước khi khai báo

@@code hoisting.js

Kết quả của `hoisting.js`:

@@out hoisting.js

- `greet` gọi được trước vì khai báo `function` được đăng ký **cả thân hàm**.
- `city` cho `undefined` rồi chạy tiếp. Lỗi im lặng kiểu này là lý do bài 002 khuyên tránh `var`.
- `add` là `const` chứa một hàm mũi tên, nên theo quy tắc của `const`.

### Trùng tên

@@code shadowing.js

Kết quả của `shadowing.js`:

@@out shadowing.js

Biến bên trong **che** (shadow) biến bên ngoài cùng tên. Biến bên ngoài không đổi. Che tên là hợp lệ nhưng dễ gây nhầm, nên đặt tên khác nhau khi có thể.

## Cùng làm (We Do): tính trung bình

Đoạn này lỗi vì `total` khai báo sai chỗ:

```js
function average(scores) {
  for (const score of scores) {
    let total = 0;
    total += score;
  }
  return total / scores.length;
}
```

1. `return` có nhìn thấy `total` không? Vì sao?
2. Giả sử nhìn thấy, `total` có cộng dồn được không?
3. Sửa bằng cách chuyển ____ lên ____.

Gợi ý: biến phải sống lâu bằng việc cần nó. Việc cộng dồn kéo dài qua mấy vòng lặp?

Đáp án: `total` thuộc khối của `for`, nên `return` không thấy; và mỗi vòng tạo một `total` mới bằng 0. Chuyển dòng khai báo lên trước vòng lặp (`we_do.js`):

@@code we_do.js

@@out we_do.js

## Tự làm (You Do)

Đoán kết quả hoặc sửa code trước khi mở lời giải trong `code/`.

1. `you_do_1.js`: có `const status = 'ready'` ở ngoài, và trong hàm `report` có `const status = 'working'`. In `report()` rồi in `status`. Kết quả là gì?
2. `you_do_2.js`: viết `shippingFee(total)`: phí 30000, miễn phí từ 200000. Biến `fee` phải khai báo ở đâu để `return` thấy nó?
3. `you_do_3.js`: sắp xếp file sao cho `main()` ở **đầu** file, các hàm phụ ở dưới. Phải dùng `function` hay hàm mũi tên?

Kết quả của bài 1:

@@out you_do_1.js

Lời giải bài 3:

@@code you_do_3.js

Cách sắp xếp này cho người đọc thấy ý chính trước, chi tiết sau.

# Lỗi hay gặp

@@code misconceptions.js

Kết quả của `misconceptions.js`:

@@out misconceptions.js

1. **`var` không theo khối.** `i` và `message` vẫn sống sau vòng `for`. `let` thì không.
2. **Tưởng biến ngoài sẽ được dùng tạm.** Trong `broken`, có `let name` ở dưới, nên **cả khối** coi `name` là biến bên trong. Dòng `console.log` rơi vào temporal dead zone và báo lỗi, dù bên ngoài có `name`.
3. **Quên khai báo.** `counter = 1` tạo ra một biến toàn cục. Trong module (bài 026) hoặc khi có `'use strict'` ở đầu file, dòng này báo `ReferenceError` ngay.

# Tóm tắt

- Tên được tìm từ scope trong ra scope ngoài.
- `let` và `const` sống trong khối `{ }` gần nhất.
- `function` dùng được trước dòng khai báo; `let`, `const` thì không.
- Khai báo biến ở scope nhỏ nhất đủ dùng.

Bài tiếp theo: `021-closures`, khi hàm vẫn nhớ scope đã sinh ra nó.
=====QUIZ
# Quiz: Phạm vi và hoisting

Trả lời mà không mở lại bài.

1. Scope là gì? Kể ba loại đã học.
2. Đoán kết quả:

   ```js
   const x = 1;
   {
     const x = 2;
   }
   console.log(x);
   ```

3. Vì sao đoạn này chạy được, còn khi đổi `hello` thành hàm mũi tên gán cho `const` thì lỗi?

   ```js
   hello();
   function hello() { console.log('hi'); }
   ```

4. Điền chỗ trống: vùng từ đầu scope tới dòng khai báo `let` gọi là ____. Chạm vào biến trong vùng này gây ____.
5. Tìm lỗi và sửa:

   ```js
   if (score >= 5) {
     const result = 'đạt';
   }
   console.log(result);
   ```

6. Đoạn sau in gì? Nếu đổi `var` thành `let` thì sao?

   ```js
   console.log(a);
   var a = 5;
   ```

7. Bên ngoài có `const tax = 0.1`. Trong hàm, dòng đầu là `console.log(tax)`, dòng sau là `const tax = 0.08`. Kết quả?
8. Viết `total = 0` mà quên `let` thì xảy ra chuyện gì trong một file thường, và trong một module?

<details><summary>Đáp án gợi ý</summary>

1. Vùng code mà một tên có hiệu lực: khối, hàm, ngoài cùng của file.
2. `1`: biến trong khối là biến khác.
3. `function` được đăng ký cả thân hàm. `const` chưa có giá trị trước dòng khai báo.
4. Temporal dead zone; `ReferenceError`.
5. `result` chỉ sống trong khối `if`. Khai báo `let result = 'không đạt'` ở ngoài rồi gán lại bên trong.
6. `undefined`; với `let` thì `ReferenceError`.
7. `ReferenceError`: cả thân hàm coi `tax` là biến bên trong. Sai hay gặp: `0.1`.
8. File thường: tạo biến toàn cục. Module: `ReferenceError`.

</details>
