# Quiz: Đồng bộ và bất đồng bộ

1. Giải thích đồng bộ và bất đồng bộ bằng một ví dụ ngoài đời của riêng bạn.
2. Trong ví dụ đăng ký, bản bất đồng bộ giảm con số nào, không giảm con số nào?
3. Người dùng cần nhận lại báo cáo làm qua hàng đợi. Mô tả ba bước với mã việc.
4. `jobs.put(x)` và `jobs.join()`: lệnh nào đứng chờ, chờ điều gì?
5. **Đoán kết quả.** Bốn đơn, mỗi đơn 0,2 giây, một worker. "Nhận đơn hết" và "pha hết" là bao nhiêu?
6. **Đoán kết quả.** Vẫn bốn đơn đó nhưng có hai worker. "Pha hết" khoảng bao nhiêu?
7. Bỏ `jobs.join()` khỏi `async_demo.py` thì kết quả thiếu những dòng nào? Vì sao?
8. **Chọn.** Đồng bộ hay bất đồng bộ, có cần mã việc không: (a) kiểm tra mật khẩu, (b) xuất Excel 100 nghìn dòng, (c) ghi lượt xem trang.
9. **Tìm lỗi trong cách nghĩ.** "Trang chạy nhanh hơn rồi, vậy máy chủ đỡ tốn sức hơn." Sai ở đâu?
10. Vì sao lỗi gửi thư khó phát hiện hơn sau khi chuyển sang bất đồng bộ?

<details>
<summary>Đáp án gợi ý</summary>

1. Đạt khi có ý: đồng bộ thì phải đứng chờ, bất đồng bộ thì làm việc khác trong lúc đợi.
2. Giảm thời gian người dùng chờ (0,6 xuống gần 0). Tổng thời gian làm vẫn 0,6.
3. Gửi yêu cầu, nhận về mã; worker lưu kết quả theo mã; hỏi lại bằng mã cho tới khi có.
4. `join` đứng chờ tới khi mọi tin đã được báo `task_done`. `put` đi tiếp ngay (với hàng đợi không giới hạn độ dài).
5. Khoảng 0,0 và 0,8 giây.
6. Khoảng 0,4 giây, vì hai worker làm cùng lúc. Sai thường gặp: vẫn 0,8.
7. Hai dòng của worker. Dòng "mọi việc xong" vẫn in nhưng số giây gần 0, sai ý nghĩa. Chương trình thoát trước khi worker làm xong.
8. (a) Đồng bộ. (b) Bất đồng bộ, cần mã việc để lấy file. (c) Bất đồng bộ, không cần.
9. Lượng việc không đổi, còn thêm việc quản lý hàng đợi. Chỉ người dùng bớt chờ.
10. Người dùng đã nhận câu trả lời và rời đi. Lỗi chỉ xảy ra ở worker, phải ghi lại và theo dõi mới thấy.

</details>
