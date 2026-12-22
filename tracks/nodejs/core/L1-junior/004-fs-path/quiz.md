# Quiz: fs và path

1. Vì sao đọc file phải `await`? Trong lúc chờ, Node.js làm gì?
2. `writeFile` và `appendFile` khác nhau thế nào khi file đã có nội dung?
3. Đường dẫn `"data/a.txt"` tính từ đâu? Viết đường dẫn tính từ file code.
4. `extname("photo.tar.gz")`, `basename("/a/b/c.txt")` cho gì?
5. Vì sao kiểm tra `error.code === "ENOENT"` rồi `throw` lỗi còn lại?
6. **Đoán output.**
   ```js
   import { join } from "node:path";
   console.log(join("a", "..", "b", "c.txt"));
   ```
7. Khi nào dùng `Promise.all` thay cho nhiều `await` nối tiếp?
8. **Tìm lỗi.** `text.split is not a function` sau khi đọc file. Hai nguyên nhân có thể?
9. **Tìm lỗi.** Chương trình chạy đúng khi đứng trong thư mục dự án, hỏng khi chạy từ nơi khác. Sửa thế nào?
10. Kiểm tra file tồn tại rồi mới đọc có chắc không gặp `ENOENT` không?

<details>
<summary>Đáp án gợi ý</summary>

1. Hàm trả về promise; `await` lấy kết quả. Trong lúc chờ, Node.js xử lý việc khác.
2. Đè hết; thêm vào cuối.
3. Thư mục đang đứng khi chạy. `join(import.meta.dirname, "data", "a.txt")`.
4. `.gz`; `c.txt`.
5. Chỉ "chưa có file" là bình thường; lỗi quyền hay file hỏng phải được biết.
6. `b/c.txt` (trên Linux, macOS).
7. Khi các việc không phụ thuộc nhau.
8. Quên `await` (đang cầm promise), hoặc quên `"utf8"` (đang cầm Buffer).
9. Dùng `import.meta.dirname` để ghép đường dẫn.
10. Không; file có thể bị xóa giữa hai bước. Cứ đọc và xử lý lỗi.

</details>
