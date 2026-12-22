# Quiz: Gọi API qua HTTP

1. Trong `https://shop.vn/items?color=red`, đâu là máy chủ, đường dẫn, tham số?
2. Mã 404 và 503 cho biết lỗi ở phía nào? Mã nào đáng thử lại?
3. Điều gì xảy ra khi `httpx.get(...)` nhận 500 mà bạn không gọi
   `raise_for_status()`?
4. Vì sao mọi lời gọi mạng cần timeout?
5. Sắp đúng thứ tự: `response.json()`, `httpx.get(...)`,
   `response.raise_for_status()`. Giải thích vì sao.
6. Người dùng gõ tên tác giả `Lan & Minh`. Vì sao nên dùng `params` thay vì
   f-string?
7. Nối tình huống với ngoại lệ: (a) rút dây mạng; (b) máy chủ trả 401; (c) nhận
   trang HTML rồi gọi `json()`.
8. **Tìm lỗi.** Đoạn này lặp vô hạn khi nào? Sửa thế nào?
   ```python
   while True:
       response = httpx.get(url, timeout=2)
       if response.status_code == 200:
           break
   ```
9. **Tìm lỗi.** `KeyError: 'price'` xuất hiện ở dòng đọc JSON, dù tuần trước vẫn
   chạy. Nêu hai việc nên kiểm tra trước.
10. Vì sao hàm `search_books` nên trả về list sách thay vì `response`?

<details>
<summary>Đáp án gợi ý</summary>

1. `shop.vn`; `/items`; `color=red`.
2. 404: phía mình, địa chỉ hoặc mã không đúng. 503: phía máy chủ, tạm thời, đáng
   thử lại.
3. Chương trình đi tiếp với phản hồi lỗi, thường hỏng ở chỗ khác khó hiểu hơn.
   Đáp án sai thường gặp: `httpx` tự báo ngoại lệ.
4. Máy chủ có thể không bao giờ trả lời; không giới hạn thì chương trình treo.
5. `get`, `raise_for_status`, `json`. Có phản hồi mới kiểm tra được, và chỉ đọc
   nội dung khi thành công.
6. `&` có nghĩa là bắt đầu tham số mới. `params` tự mã hóa nên giá trị giữ nguyên.
7. (a) `httpx.RequestError` (cụ thể là lỗi kết nối); (b) `httpx.HTTPStatusError`
   nếu gọi `raise_for_status()`; (c) `JSONDecodeError`.
8. Khi máy chủ luôn trả mã khác 200, ví dụ 404. Giới hạn số lần thử bằng
   `for attempt in range(3):`, và dừng ngay với 4xx.
9. Mã trạng thái (có thể đang là 4xx/5xx), và nội dung thật bằng `response.text`
   xem API có đổi tên trường không.
10. Chỗ gọi chỉ cần dữ liệu; mọi chi tiết HTTP nằm một chỗ nên dễ đổi và dễ kiểm
    tra.

</details>
