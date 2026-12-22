# Quiz: async/await

Trả lời mà không mở lại bài.

1. Hàm `async` có `return 5` trả về gì cho nơi gọi?
2. Viết lại bằng `async/await`: `getUser(1).then((u) => getOrders(u)).then(show).catch(report)`.
3. Đoán thứ tự in:

   ```js
   async function f() {
     console.log('A');
     await null;
     console.log('B');
   }
   f();
   console.log('C');
   ```

4. Ba lời gọi độc lập, mỗi cái 1 giây. Đoạn sau mất bao lâu? Sửa để còn khoảng 1 giây.

   ```js
   const a = await load('a');
   const b = await load('b');
   const c = await load('c');
   ```

5. `if (hasPermission(user)) { ... }` với `hasPermission` là hàm `async`. Nguy hiểm ở đâu?
6. Vì sao `orders.forEach(async (o) => { await save(o); }); console.log('đã lưu hết');` in sai sự thật? Viết lại.
7. Trong `try`, vì sao `return await save()` khác `return save()`?
8. Có 1000 ảnh cần tải lên. Vì sao `Promise.all(images.map(upload))` có thể gây rắc rối? Nên làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Promise thành công với giá trị 5.
2. `try { const u = await getUser(1); show(await getOrders(u)); } catch (e) { report(e); }`
3. `A C B`.
4. 3 giây. `const [a, b, c] = await Promise.all([load('a'), load('b'), load('c')]);`
5. Promise luôn truthy nên ai cũng được phép. Thêm `await`.
6. `forEach` không chờ. `for (const o of orders) await save(o);` hoặc `await Promise.all(orders.map(save))`.
7. Không có `await` thì lỗi xảy ra sau khi rời `try`, `catch` không bắt được.
8. 1000 kết nối cùng lúc làm quá tải máy bạn hoặc máy chủ. Giới hạn số việc đồng thời.

</details>
