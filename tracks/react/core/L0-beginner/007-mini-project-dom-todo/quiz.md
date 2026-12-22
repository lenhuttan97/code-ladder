# Quiz: Mini-project Todo bằng DOM

1. State là gì? Trong Todo, state gồm những gì?
2. Kể đường đi từ lúc bấm nút Xóa tới lúc trang đổi.
3. Vì sao số việc còn lại nên tính trong `render()` thay vì lưu thành biến?
4. Vì sao mỗi việc cần `id`?
5. Sau `render()`, vì sao con trỏ bàn phím mất chỗ?
6. **Đoán kết quả.** Với `wrong_two_places.js`: thêm ba việc, xóa hai. Danh sách có mấy dòng, trang ghi gì?
7. **Tìm lỗi.**
   ```js
   function removeTask(id) {
     tasks = tasks.filter((task) => task.id === id);
     render();
   }
   ```
8. **Tìm lỗi.** Mỗi lần thêm một việc, các việc cũ hiện lặp lại. `render()` có thể sai ở đâu?
9. So sánh "vẽ lại hết" và "chỉ sửa chỗ thay đổi": mỗi cách được gì, mất gì?
10. React giúp gì ở chỗ này? Trả lời trong hai câu.

<details>
<summary>Đáp án gợi ý</summary>

1. Dữ liệu của ứng dụng mà giao diện dựa vào: mảng `tasks` (và `nextId`).
2. Sự kiện `click`, `removeTask(id)` tạo mảng mới không có việc đó, `render()` vẽ lại danh sách và dòng đếm.
3. Có hai nơi giữ cùng một thông tin thì phải nhớ sửa cả hai, và sẽ có lúc quên.
4. Chữ có thể trùng, vị trí thì thay đổi.
5. Các phần tử cũ, gồm cả cái đang được chọn, bị thay bằng phần tử mới.
6. Một dòng; "Còn 3 việc". Sai thường gặp: "Còn 1 việc".
7. Điều kiện ngược: giữ lại đúng việc cần xóa. Phải là `!==`.
8. Dùng `append` mà không dọn cái cũ. Dùng `replaceChildren`.
9. Vẽ lại hết: code đơn giản, luôn khớp; mất con trỏ và chữ gõ dở, tốn công. Sửa từng chỗ: mượt; phải nhớ mọi chỗ liên quan, dễ lệch.
10. Bạn mô tả giao diện theo state như thể vẽ lại hết. React so với lần trước và chỉ sửa phần khác nhau, nên giữ được con trỏ.

</details>
