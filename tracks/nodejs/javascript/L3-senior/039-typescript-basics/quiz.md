# Quiz: TypeScript căn bản

Trả lời mà không mở lại bài.

1. `node app.ts` chạy không lỗi. Có kết luận được là code đúng kiểu không? Vì sao?
2. Điền kiểu: `function greet(name____, times____ = 1)____ { ... }`, trả về một chuỗi.
3. `interface Book` có `title` bắt buộc và `year` có thể vắng. Viết ra.
4. Biến nào nên ghi kiểu, biến nào để TypeScript tự suy luận?
5. Đọc lỗi: `Argument of type 'string' is not assignable to parameter of type 'number'`. Lỗi nằm ở hàm hay ở nơi gọi?
6. Vì sao `enum` không chạy được bằng `node` còn `interface` thì được?
7. `any` và `unknown` khác nhau thế nào khi gọi `value.toUpperCase()`?
8. Hàm `average([])` nên trả gì, và kiểu trả về viết sao cho người gọi không quên?

<details><summary>Đáp án gợi ý</summary>

1. Không. Node.js xóa chú thích, không kiểm tra.
2. `name: string`, `times: number = 1`, `: string`. Có giá trị mặc định thì cũng có thể bỏ `: number`.
3. `interface Book { title: string; year?: number }`.
4. Ghi cho tham số và kết quả hàm. Biến có giá trị ban đầu thì để suy luận.
5. Ở nơi gọi: đưa chuỗi vào tham số số.
6. `interface` xóa đi là xong. `enum` phải sinh ra object JavaScript.
7. `any` cho qua. `unknown` báo lỗi tới khi bạn kiểm tra kiểu.
8. `undefined`, với kiểu `number | undefined`.

</details>
