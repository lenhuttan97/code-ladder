# Quiz: JSONB

1. `json` và `jsonb` khác nhau thế nào? Chọn cái nào mặc định?
2. `data -> 'a'` và `data ->> 'a'` với `{"a": "x"}` cho gì?
3. `@>` hỏi điều gì? Viết điều kiện "có nhãn `sale`" cho `{"tags": ["new", "sale"]}`.
4. Khóa không tồn tại thì `->>` trả về gì?
5. Index GIN giúp điều kiện nào: `attrs @> '{"a": 1}'` hay `attrs ->> 'a' = '1'`?
6. **Đoán kết quả.** `SELECT '{"a": 1, "b": 2}'::jsonb || '{"b": 3}'::jsonb - 'a';` (`-` ưu tiên hơn `||`).
7. **Tìm lỗi.** Lọc `attrs ->> 'price' < '90'` lại lấy ra cả hàng giá 100. Vì sao?
8. **Tìm lỗi.** Cập nhật `attrs || '{"address": {"city": "Huế"}}'` làm mất mã bưu chính.
9. Cột thường hay `jsonb`: (a) email người dùng; (b) phản hồi nguyên bản của cổng thanh toán; (c) khóa của danh mục?
10. Kiểm tra một câu truy vấn có dùng index không bằng cách nào?

<details>
<summary>Đáp án gợi ý</summary>

1. `json` giữ nguyên chuỗi; `jsonb` đã phân tích, đọc nhanh, tạo index được. Mặc định `jsonb`.
2. `"x"` (JSON) và `x` (chữ).
3. Vế trái có chứa vế phải không. `data @> '{"tags": ["sale"]}'`.
4. `NULL`.
5. Chỉ `@>`.
6. `{"a": 1, "b": 3}`: `'{"b": 3}' - 'a'` tính trước và không đổi gì, rồi mới gộp.
7. So chuỗi: `'100' < '90'`. Ép kiểu sang số.
8. `||` thay cả object `address`. Dùng `jsonb_set(attrs, '{address,city}', '"Huế"')`.
9. (a) cột; (b) `jsonb`; (c) cột kèm khóa ngoại.
10. `EXPLAIN`, xem có `Index Scan`/`Bitmap Index Scan` hay `Seq Scan`.

</details>
