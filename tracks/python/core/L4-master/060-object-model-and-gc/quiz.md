# Quiz: Object model và bộ nhớ

Trả lời mà không mở lại bài.

1. `b = a` với `a` là một list. Có bao nhiêu list? `b.append(1)` ảnh hưởng gì tới `a`?
2. Khi nào CPython hủy một đối tượng ngay lập tức?
3. Vì sao đếm tham chiếu không đủ? Vẽ một ví dụ nhỏ nhất.
4. Dịch vụ Python tăng bộ nhớ đều đặn dù có `gc`. Bạn tìm loại cấu trúc nào trước tiên?
5. `sys.getsizeof` của list 1 triệu chuỗi trả về khoảng 8 MB. Con số này thiếu gì?
6. `x is y` đúng với 256 và sai với 257. Kết luận gì về `is`?
7. Cần cache ảnh nhưng không muốn giữ ảnh không ai dùng. Dùng gì?
8. Vì sao không nên đóng file trong `__del__`?

<details><summary>Đáp án gợi ý</summary>

1. Một list, hai tên. `a` cũng thấy phần tử mới.
2. Khi số tham chiếu tới nó về 0.
3. Hai đối tượng trỏ lẫn nhau, hoặc một list chứa chính nó: không còn tên nào nhưng số đếm vẫn từ 1 trở lên.
4. Dict, list, cache ở mức module hoặc trong đối tượng sống lâu, ví dụ `@cache` không giới hạn. Sai thường gặp: đổ lỗi cho `gc`.
5. Chỉ tính các con trỏ, chưa tính bản thân các chuỗi.
6. `is` so danh tính, phụ thuộc cách cài đặt dùng chung số nhỏ. So giá trị phải dùng `==`.
7. `weakref.WeakValueDictionary`.
8. Không biết nó chạy lúc nào, nhất là khi có vòng tham chiếu hoặc lúc chương trình tắt. Dùng `with`.

</details>
