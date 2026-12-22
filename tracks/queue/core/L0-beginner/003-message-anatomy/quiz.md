# Quiz: Một tin nhắn gồm gì

1. Header và payload khác nhau thế nào? Nêu cách quyết định một thông tin nằm ở đâu.
2. **Xếp chỗ.** (a) số lượng ly, (b) mã tin, (c) địa chỉ giao hàng, (d) loại tin, (e) giờ khách muốn nhận hàng, (f) giờ tạo tin.
3. Vì sao phải đổi tin thành JSON trước khi gửi?
4. Tin `price.answered` trả lời câu hỏi `m-42`. `correlation_id` là gì? `id` của tin trả lời có phải `m-42` không?
5. `order_id` và `id` của tin khác nhau ở điểm nào? Một đơn có thể có nhiều tin không?
6. **Đoán kết quả.** Hai câu hỏi `m-1` (trà), `m-2` (cà phê). Trả lời đầu tiên về có `correlation_id` là `m-2`, giá 25000. Món nào giá 25000?
7. **Tìm lỗi.** `json.dumps({"at": datetime.now()})` báo `TypeError`. Vì sao, sửa thế nào?
8. **Tìm lỗi.** Producer đổi tên trường `email` thành `mail` lúc 9 giờ. Lỗi hiện ở đâu, vào lúc nào?
9. Cần xử lý một video 500 MB qua hàng đợi. Tin nhắn nên chứa gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Header là thông tin về tin nhắn, payload là dữ liệu của việc. Chương trình không hiểu công việc mà vẫn cần thì để ở header.
2. Header: b, d, f. Payload: a, c, e. Sai thường gặp: để (e) ở header vì nó cũng là giờ; đó là yêu cầu của khách, không phải thông tin về tin.
3. Hai bên là hai chương trình, có thể khác ngôn ngữ; chúng chỉ trao đổi được chữ hoặc byte.
4. `m-42`. Không: tin trả lời có `id` riêng.
5. `id` nhận ra một tin, `order_id` nhận ra một đơn. Có: tạo, sửa, hủy là ba tin về cùng một đơn.
6. Cà phê, dù nó được hỏi sau. Sai thường gặp: trà, vì ghép theo thứ tự.
7. JSON không có kiểu ngày giờ. Dùng `datetime.now(timezone.utc).isoformat()`.
8. Ở consumer, `KeyError: 'email'`, khi nó lấy tới tin gửi sau 9 giờ. Producer không thấy lỗi gì.
9. Đường dẫn tới video trong kho file, kèm mã và loại việc.

</details>
