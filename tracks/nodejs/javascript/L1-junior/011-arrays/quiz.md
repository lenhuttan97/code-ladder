# Quiz: Mảng

1. Mảng 5 phần tử: vị trí đầu, vị trí cuối, `length`?
2. `push` và `pop` trả về gì?
3. Vì sao `const list = []` mà vẫn `list.push(1)` được?
4. `for...of` và `for...in` khác nhau thế nào trên mảng?
5. **Đoán output.**
   ```js
   const a = ["x", "y", "z"];
   a.shift();
   a.unshift("w");
   console.log(a, a.length);
   ```
6. **Đoán output.**
   ```js
   const a = [1, 2];
   const b = a;
   const c = [...a];
   b[0] = 9;
   console.log(a[0], c[0], a === b, a === c);
   ```
7. `[7, 8][5]` cho gì? Ngôn ngữ khác thường làm gì?
8. **Tìm lỗi.** Tổng ra `NaN` với mảng số bình thường. Bạn xem dòng nào trước?
9. **Tìm lỗi.** `const last = items[-1];` cho `undefined`. Viết hai cách đúng.
10. Viết `average(numbers)`, mảng rỗng trả về 0.

<details>
<summary>Đáp án gợi ý</summary>

1. 0, 4, 5.
2. `push`: độ dài mới. `pop`: phần tử bị xóa.
3. `const` cấm gán lại biến, không cấm sửa mảng nó trỏ tới.
4. `of` cho giá trị; `in` cho vị trí dạng chuỗi.
5. `[ 'w', 'y', 'z' ] 3`.
6. `9 1 true false`.
7. `undefined`. Nhiều ngôn ngữ báo lỗi vượt biên.
8. Điều kiện vòng lặp: `<=` thay vì `<`.
9. `items.at(-1)` hoặc `items[items.length - 1]`.
10. ```js
    function average(numbers) {
      if (numbers.length === 0) {
        return 0;
      }
      let total = 0;
      for (const number of numbers) {
        total += number;
      }
      return total / numbers.length;
    }
    ```

</details>
