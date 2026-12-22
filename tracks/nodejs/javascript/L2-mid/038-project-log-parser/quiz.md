# Quiz: Phân tích log

Trả lời mà không mở lại bài.

1. Vì sao `parseLine` trả về `null` thay vì ném lỗi?
2. Regex đã khớp mà vẫn phải kiểm tra `Invalid Date`. Cho một ví dụ.
3. Log ghi 23:10 UTC. Ở Việt Nam là mấy giờ, ngày nào?
4. Viết đoạn đếm số lần xuất hiện của mỗi `service` bằng `Map`.
5. Hai thông điệp `user 5 not found` và `user 81 not found` cần gom làm một. Viết biểu thức.
6. Phần nào phải sửa nếu báo cáo cần xuất JSON thay vì chữ? Phần nào giữ nguyên?
7. Vì sao tạo `Intl.DateTimeFormat` bên ngoài vòng lặp?
8. Báo cáo ghi "0 lỗi, bỏ qua 5000 dòng". Bạn nên nghi ngờ điều gì?

<details><summary>Đáp án gợi ý</summary>

1. Dòng hỏng là chuyện thường trong log; một dòng không nên dừng cả báo cáo.
2. `2026-13-45T99:00:00Z`: đúng số chữ số, sai ý nghĩa.
3. 6:10 sáng ngày hôm sau.
4. `counts.set(service, (counts.get(service) ?? 0) + 1)` trong vòng lặp.
5. `message.replace(/\d+/g, '#')`.
6. Chỉ `render`. `parseLine`, `parseLines`, `summarise` giữ nguyên.
7. Tạo nó tốn thời gian, và nó dùng lại được cho mọi dòng.
8. Định dạng log đã đổi và regex không còn khớp.

</details>
