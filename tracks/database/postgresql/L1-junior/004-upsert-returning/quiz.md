# Quiz: UPSERT và RETURNING

1. Vì sao "`SELECT` xem có chưa rồi `INSERT`" không an toàn?
2. `ON CONFLICT (email)` đòi hỏi điều gì ở cột `email`?
3. `EXCLUDED.price` và `products.price` trong `DO UPDATE` là gì?
4. `DO NOTHING` khi trùng: có lỗi không? `RETURNING` cho gì?
5. Viết upsert cộng dồn điểm: bảng `scores (player PRIMARY KEY, points)`.
6. **Đoán kết quả.** `scores` có `('Lan', 5)`. Chạy upsert ở câu 5 với `('Lan', 3)`, `('Minh', 1)`. Bảng còn gì?
7. **Tìm lỗi.** `there is no unique or exclusion constraint matching the ON CONFLICT specification`.
8. **Tìm lỗi.** `ON CONFLICT DO UPDATE command cannot affect row a second time`.
9. Làm sao biết một dòng vừa được thêm mới hay cập nhật (PostgreSQL 18)?
10. `DELETE ... RETURNING *` hữu ích lúc nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Người khác có thể ghi vào giữa hai câu, dẫn tới trùng khóa hoặc mất cập nhật.
2. Có `UNIQUE` hoặc là khóa chính.
3. Giá trị định ghi; giá trị đang có.
4. Không lỗi; không dòng nào.
5. ```sql
   INSERT INTO scores VALUES ('Lan', 3)
   ON CONFLICT (player) DO UPDATE SET points = scores.points + EXCLUDED.points;
   ```
6. `Lan 8`, `Minh 1`.
7. Cột trong `ON CONFLICT` chưa có ràng buộc duy nhất.
8. Dữ liệu đưa vào có hai dòng cùng khóa; gộp trước.
9. `RETURNING old.id IS NULL`: đúng là thêm mới.
10. Ghi nhật ký, chuyển sang bảng lưu trữ, hoặc cho người dùng biết đã xóa gì.

</details>
