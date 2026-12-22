# Quiz: Phân tích khấu hao

Trả lời mà không mở lại bài.

1. Chi phí khấu hao là gì? Nó khác chi phí trung bình của bảng băm ở điểm nào?
2. Mảng động mở rộng thêm 100 ô mỗi lần đầy. Tổng chi phí của n lần `append` là bao nhiêu? Vì sao 100 hay 1000 ô cũng không cứu được?
3. Trong cách trả trước với phí 3 đồng, ba đồng đó dùng vào việc gì?
4. Vì sao không nên thu nhỏ mảng ngay khi nó còn đầy một nửa? Nêu một dãy thao tác xấu.
5. Vòng `while` trong vòng `for` của stack đơn điệu: vì sao tổng vẫn O(n)?
6. Nối cây nhỏ vào cây lớn giữ chiều cao union-find ở mức nào? Lập luận bằng một câu.
7. Dùng định lý thợ: T(n) = 3·T(n/3) + n; T(n) = 8·T(n/2) + n².
8. Dịch vụ của bạn cam kết mỗi yêu cầu dưới 1 ms. Vì sao "O(1) khấu hao" chưa đủ để yên tâm?

<details><summary>Đáp án gợi ý</summary>

1. Tổng chi phí tệ nhất của cả dãy chia đều cho mỗi thao tác, đúng với mọi dữ liệu. O(1) của bảng băm dựa trên giả định hàm băm rải đều.
2. O(n²): có n/100 lần mở rộng, mỗi lần chép trung bình n/2 phần tử. Đổi 100 thành 1000 chỉ chia cho hằng số.
3. Ghi chính nó, để dành cho lần nó bị chép, để dành cho lần một phần tử cũ bị chép.
4. Thêm, xóa, thêm, xóa ở đúng ranh giới: lần nào cũng sao chép cả mảng.
5. Mỗi phần tử vào stack một lần và ra nhiều nhất một lần. Sai thường gặp: thấy hai vòng lặp là kết luận O(n²).
6. Log₂ n: một phần tử sâu thêm một bậc chỉ khi nhóm chứa nó lớn ít nhất gấp đôi, và việc đó xảy ra nhiều nhất log₂ n lần.
7. n log n (d = 1 = log₃3); n³ (log₂8 = 3 > 2).
8. Từng thao tác riêng lẻ vẫn có thể rất chậm, ví dụ lần mở rộng phải chép cả mảng.

</details>
