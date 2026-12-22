# Quiz: Iterator và generator

Trả lời mà không mở lại bài.

1. `for...of` cần đối tượng có gì? Iterator cần có gì?
2. Vì sao mảng lặp được còn `{ a: 1 }` thì không? Muốn lặp object thì viết thế nào?
3. Đoán những gì được in:

   ```js
   function* g() { console.log('A'); yield 1; console.log('B'); }
   const it = g();
   console.log('C');
   it.next();
   ```

4. Viết generator `countdown(n)` cho ra `n, n-1, ..., 1`.
5. `const it = countdown(3); [...it]; [...it];` lần hai cho gì?
6. Vì sao `while (true) { yield id++; }` không làm treo chương trình?
7. Thêm một phương thức để `for (const song of playlist)` chạy được, với bài hát nằm trong `this.songs`.
8. `yield` và `yield*` khác nhau thế nào khi áp dụng lên `[1, 2]`?

<details><summary>Đáp án gợi ý</summary>

1. Phương thức `Symbol.iterator` trả về iterator; iterator có `next()` trả về `{ value, done }`.
2. Mảng có sẵn `Symbol.iterator`. `for (const [key, value] of Object.entries(obj))`.
3. `C`, `A`. `B` chưa in, vì hàm dừng ở `yield`.
4. `function* countdown(n) { while (n > 0) { yield n; n -= 1; } }`
5. `[]`: generator đã cạn.
6. Hàm dừng ở mỗi `yield` cho tới khi có người gọi `next()`.
7. `*[Symbol.iterator]() { yield* this.songs; }`
8. `yield [1, 2]` cho một phần tử là cả mảng; `yield* [1, 2]` cho hai phần tử.

</details>
