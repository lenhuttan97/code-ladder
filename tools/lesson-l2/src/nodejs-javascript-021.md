title: Closure: hàm nhớ nơi nó được sinh ra
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích closure là gì bằng một ví dụ bộ đếm.
2. Dùng closure để giữ trạng thái riêng mà bên ngoài không sửa được.
3. Viết hàm tạo ra hàm khác, có sẵn cấu hình.
4. Dự đoán kết quả khi hàm được tạo trong vòng lặp với `var` và với `let`.

# Giải thích

Bài 020 nói hàm bên trong nhìn thấy biến của hàm bên ngoài. Vậy khi hàm bên ngoài đã chạy xong thì sao? Biến của nó đáng lẽ phải biến mất.

Nhưng nếu hàm bên trong được trả ra ngoài và còn dùng tới biến đó, JavaScript **giữ biến lại**. Hàm cùng với những biến nó còn nhớ gọi là **closure**.

Hãy tưởng tượng một người đi làm xa mang theo chìa khóa nhà cũ. Ngôi nhà vẫn còn đó vì vẫn có người giữ chìa, và người khác không có chìa thì không vào được.

Hai điều cần nhớ:

- Closure nhớ **chính biến đó**, không phải bản chụp giá trị lúc tạo.
- Mỗi lần gọi hàm bên ngoài tạo ra một bộ biến **mới**, nên các closure không ảnh hưởng nhau.

# Ví dụ

## Ví dụ mẫu (I Do)

### Bộ đếm có trạng thái riêng

@@code demo.js

Kết quả của `demo.js`:

@@out demo.js

- `count` nằm trong `createCounter`, đã chạy xong từ lâu, nhưng vẫn tăng qua mỗi lần gọi.
- `visits` và `orders` đến từ hai lần gọi khác nhau, nên có hai biến `count` khác nhau.
- Bên ngoài không có cách nào đặt lại `count`. Chỉ có thể gọi hàm.

### Hàm được cấu hình sẵn

@@code configure.js

Kết quả của `configure.js`:

@@out configure.js

`createDiscount(10)` trả về một hàm đã nhớ `percent = 10`. Nhờ vậy, hàm nhận một tham số này đưa thẳng vào `map` được.

### Nhớ biến, không nhớ giá trị

@@code live_variable.js

Kết quả của `live_variable.js`:

@@out live_variable.js

## Cùng làm (We Do): tài khoản không sửa trộm được

```js
function createAccount(initialBalance) {
  let balance = ____;
  return {
    deposit(amount) {
      ____;
    },
    getBalance() {
      return ____;
    },
  };
}

const account = createAccount(100);
account.deposit(50);
account.balance = 1000000;
console.log(account.getBalance()); // ____
```

Gợi ý: `account.balance = ...` tạo ra một thuộc tính của object. Nó có phải là biến `balance` trong closure không?

Đáp án (`we_do.js`):

@@code we_do.js

@@out we_do.js

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: `once(fn)` trả về hàm chỉ chạy `fn` **một lần**; các lần sau trả về kết quả cũ. Hợp cho việc kết nối hay khởi tạo.
2. `you_do_2.js`: `memoize(fn)` nhớ kết quả theo tham số, để không tính lại. Cần nhớ gì trong closure?
3. `you_do_3.js`: `createIdGenerator('DH')` trả về hàm sinh `DH-001`, `DH-002`, ...

Lời giải bài 1:

@@code you_do_1.js

@@out you_do_1.js

Dòng `connecting to` chỉ xuất hiện một lần. `(...args)` gom mọi tham số lại để chuyển cho `fn`.

# Lỗi hay gặp

@@code misconceptions.js

Kết quả của `misconceptions.js`:

@@out misconceptions.js

1. **Tạo hàm trong vòng lặp `var`.** Chỉ có **một** biến `i` cho cả vòng lặp, và khi các hàm chạy thì nó đã là 3. `let` tạo biến mới cho mỗi vòng.
2. **Đặt trạng thái ra ngoài hàm tạo.** Mọi bộ đếm dùng chung `shared`. Khai báo biến **bên trong** hàm tạo.
3. **Trả ra chính mảng bên trong.** Người gọi nhận tham chiếu và sửa được dữ liệu "riêng". Trả về bản sao: `[...items]` (bài 016).

Closure cũng giữ dữ liệu trong bộ nhớ chừng nào hàm còn được dùng. Đừng để một hàm sống lâu nhớ tới một mảng khổng lồ mà nó không cần.

# Tóm tắt

- Closure là hàm kèm các biến bên ngoài mà nó còn dùng.
- Mỗi lần gọi hàm tạo sinh ra một bộ biến riêng.
- Dùng closure để giấu trạng thái và để cấu hình sẵn một hàm.
- Closure nhớ biến, không nhớ giá trị lúc tạo.

Bài tiếp theo: `022-this-binding`, một thứ **không** được nhớ theo nơi hàm sinh ra: `this`.
=====QUIZ
# Quiz: Closure

Trả lời mà không mở lại bài.

1. Giải thích closure trong hai câu, có dùng ví dụ của riêng bạn.
2. Đoán kết quả:

   ```js
   const a = createCounter();
   const b = createCounter();
   a(); a();
   console.log(a(), b());
   ```

3. Viết `createGreeter(greeting)` sao cho `createGreeter('Chào')('Lan')` trả về `'Chào Lan'`.
4. Đoán kết quả, và giải thích:

   ```js
   let rate = 2;
   const convert = (n) => n * rate;
   rate = 3;
   console.log(convert(10));
   ```

5. Vì sao `account.balance = 0` không làm đổi số dư trong ví dụ tài khoản?
6. Ba nút bấm được gắn hàm trong vòng `for (var i ...)` đều báo "nút 3". Vì sao? Sửa bằng một từ.
7. Hàm `getItems: () => items` làm lộ dữ liệu riêng thế nào? Sửa ra sao?
8. `memoize` có nên dùng cho hàm trả về giá vàng hiện tại không?

<details><summary>Đáp án gợi ý</summary>

1. Hàm cùng với các biến của scope sinh ra nó, vẫn dùng được sau khi hàm bên ngoài đã xong.
2. `3 1`.
3. `const createGreeter = (greeting) => (name) => `${greeting} ${name}`;`
4. `30`: closure nhớ biến `rate`, không nhớ giá trị cũ.
5. Nó tạo thuộc tính mới trên object, còn số dư nằm ở biến trong closure.
6. Cả ba hàm dùng chung một `i`, lúc bấm đã là 3. Đổi `var` thành `let`.
7. Trả về tham chiếu tới mảng thật nên người gọi sửa được. Trả về `[...items]`.
8. Không: kết quả thay đổi theo thời gian mà tham số không đổi.

</details>
