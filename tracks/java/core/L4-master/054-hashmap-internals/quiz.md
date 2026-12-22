# Quiz: Bên trong HashMap

Trả lời mà không mở lại bài.

1. Kể các bước từ khóa tới bucket.
2. Bảng 16 bucket, mã băm đã trộn là 35. Bucket nào? Sau khi tăng lên 32 thì sao?
3. Vì sao số bucket là lũy thừa của 2?
4. `hashCode` luôn trả về 1. Map có sai không? Có vấn đề gì?
5. `HashMap` mặc định resize ở mục thứ mấy?
6. Bạn đưa một `List` vào làm khóa rồi thêm phần tử vào `List` đó. Mô tả trạng thái của map.
7. Class có `equals` đúng nhưng `map.get(new Seat(7))` trả về `null`. Nguyên nhân và cách sửa?
8. Vì sao `map.put(k, map.get(k) + 1)` sai khi nhiều thread cùng chạy, kể cả với `ConcurrentHashMap`?

<details><summary>Đáp án gợi ý</summary>

1. `hashCode()`, trộn nửa cao vào nửa thấp, `&` với số bucket − 1.
2. 35 & 15 = 3; 35 & 31 = 3. Mục này ở nguyên chỗ.
3. Để thay phép chia lấy dư bằng `&`, và khi gấp đôi mỗi mục chỉ ở yên hoặc dời một khoảng cố định.
4. Vẫn đúng, nhưng mọi khóa vào một bucket nên tra cứu chậm dần theo số mục.
5. Mục thứ 13 (vượt 0,75 × 16 = 12).
6. Mục vẫn còn nhưng nằm ở bucket của mã băm cũ. Không tìm được bằng khóa, vẫn đếm trong `size`.
7. Thiếu `hashCode`, nên tra ở bucket khác. Viết `hashCode` khớp với `equals` hoặc dùng `record`.
8. Đọc và ghi là hai thao tác; thread khác chen giữa làm mất một lần tăng. Dùng `merge(k, 1, Integer::sum)`.

</details>
