# Quiz: Bảng băm

1. Kể các bước để `get("bút")` tìm ra giá trị.
2. Va chạm là gì? Vì sao không thể tránh hẳn?
3. Vì sao mỗi ngăn phải lưu cả khóa?
4. 12 cặp trong 16 ngăn: load factor bao nhiêu? Thêm một cặp nữa với ngưỡng 0,75 thì sao?
5. Vì sao khi tăng số ngăn phải xếp lại từng cặp?
6. **Đoán kết quả.** 5 ngăn, `hash` của số là chính nó. Các khóa 7, 12, 3, 8 nằm ở ngăn nào? Ngăn dài nhất?
7. Khi nào tra cứu thành O(n)? Kẻ xấu lợi dụng điều này thế nào?
8. **Tìm lỗi.** `buckets = [[]] * 8` gây chuyện gì?
9. **Tìm lỗi.** Trong Java, lớp `Point` có `equals` nhưng không có `hashCode`. `map.get(new Point(1, 2))` trả về `null`. Vì sao?
10. Vì sao `HashMap` không giữ các phần tử theo thứ tự tăng dần?

<details>
<summary>Đáp án gợi ý</summary>

1. Tính `hash`, lấy dư theo số ngăn, tới ngăn đó, so từng khóa bằng `==`.
2. Hai khóa rơi vào cùng ngăn. Khóa thì vô số, ngăn thì hữu hạn.
3. Trong một ngăn có thể có nhiều khóa; phải so mới biết cặp nào đúng.
4. 0,75, vừa bằng ngưỡng. Thêm nữa thành 13/16, vượt ngưỡng nên gấp đôi thành 32 ngăn.
5. `hash % số_ngăn` đổi khi số ngăn đổi.
6. 7 → 2, 12 → 2, 3 → 3, 8 → 3. Dài nhất là 2.
7. Khi mọi khóa rơi vào một ngăn. Kẻ xấu gửi nhiều khóa cùng ngăn để làm máy chủ chậm; vì vậy Python làm ngẫu nhiên `hash` của chuỗi ở mỗi
   lần chạy.
8. Cả 8 ngăn là một list; mọi khóa hiện ở mọi ngăn.
9. Hai đối tượng bằng nhau có `hashCode` khác nhau nên tìm ở ngăn khác.
10. Vị trí do `hash` quyết định, không liên quan tới lớn nhỏ.

</details>
