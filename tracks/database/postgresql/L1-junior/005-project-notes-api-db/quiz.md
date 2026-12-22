# Quiz: Mini-project ghi chú

1. Vì sao mã ghi chú do điện thoại sinh?
2. Phần nào của ghi chú để trong `jsonb`? Vì sao tiêu đề thì không?
3. Hai điều kiện trong `WHERE` của `DO UPDATE` bảo vệ khỏi những gì?
4. Upsert không trả về dòng nào. Hai lý do có thể? API nên trả lời sao?
5. `tags @> '{a,b}'` và `tags && '{a,b}'` khác nhau thế nào?
6. **Đoán kết quả.** `display` đang là `{"a": 1, "b": 2}`, gửi lên `{"b": 5}`, dùng `||`. Kết quả?
7. **Tìm lỗi.** Sắp `ORDER BY (display ->> 'pinned')::boolean DESC` thì ghi chú không có khóa `pinned` lại đứng đầu.
8. **Tìm lỗi.** Bản cũ gửi muộn đè mất bản mới. Thiếu gì?
9. Đổi tên nhãn với `text[]` phải sửa bao nhiêu dòng? Với bảng nhãn riêng?
10. Khi nào nên bỏ `text[]` để chuyển sang bảng nối?

<details>
<summary>Đáp án gợi ý</summary>

1. Tạo được lúc mất mạng, và gửi lại vẫn cùng mã nên không trùng.
2. Phần hiển thị. Tiêu đề ghi chú nào cũng có, cần ràng buộc.
3. Bản cũ đè bản mới; người khác ghi đè dữ liệu không phải của họ.
4. Bản này đã lưu rồi (hoặc cũ hơn), hoặc sai chủ. Trường hợp đầu trả thành công; trường hợp sau trả 404 hoặc 403. Phân biệt bằng một câu `SELECT`.
5. Có đủ cả hai; có ít nhất một.
6. `{"a": 1, "b": 5}`.
7. `NULL` đứng trước khi sắp giảm dần. `COALESCE(..., false)` hoặc `NULLS LAST`.
8. `WHERE notes.version < EXCLUDED.version`.
9. Mọi dòng có nhãn đó; một dòng.
10. Khi nhãn cần thông tin riêng (màu, người tạo) hoặc cần khóa ngoại.

</details>
