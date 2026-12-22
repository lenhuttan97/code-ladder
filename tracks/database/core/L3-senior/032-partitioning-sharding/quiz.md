# Quiz: Partition và sharding

Trả lời mà không mở lại bài.

1. Partition và sharding khác nhau ở điểm nào? Cái nào chia được lượng ghi ra nhiều máy?
2. Bảng `logs` chia theo tháng. Truy vấn nào hưởng lợi, truy vấn nào không?
   a) `WHERE created_on >= '2026-12-01'`
   b) `WHERE user_id = 7`
3. Vì sao bỏ một partition nhanh hơn `DELETE` các hàng của tháng đó?
4. Shard theo `customer_id`. Truy vấn "10 đơn lớn nhất hệ thống" chạy thế nào? Mỗi shard phải trả về bao nhiêu hàng, và vì sao?
5. Ứng dụng giao đồ ăn chọn khóa shard là `city`. Dự đoán vấn đề. Băm `city` có giải quyết được không?
6. Shard A có 2 đơn, trung bình 100. Shard B có 8 đơn, trung bình 50. Trung bình chung là bao nhiêu? Cách tính nào cho kết quả sai?
7. Chuyển từ `hash % 4` sang `hash % 5` gây ra chuyện gì? Dùng ngăn cố định thì khác thế nào?
8. Vì sao không dùng `hash()` có sẵn của Python để chọn shard cho một chuỗi?
9. Trang chậm, bảng có 3 triệu hàng, đồng nghiệp đề nghị sharding. Bạn kiểm tra những gì trước?

<details><summary>Đáp án gợi ý</summary>

1. Partition chia bảng trong một máy; sharding chia dữ liệu ra nhiều máy. Sharding mới chia được lượng ghi.
2. a) hưởng lợi, chỉ đọc mảnh cần. b) không, phải xem mọi mảnh.
3. Bỏ cả bảng con thay vì tìm và xóa từng hàng.
4. Hỏi mọi shard rồi gộp. Mỗi shard trả 10 hàng, vì cả 10 đơn lớn nhất có thể nằm trên một shard.
5. Thành phố lớn dồn hết vào một shard. Băm không giúp: cùng một thành phố luôn ra cùng một shard.
6. (2 × 100 + 8 × 50) / 10 = 60. Lấy (100 + 50) / 2 = 75 là sai.
7. Khoảng 80% khách đổi shard. Với ngăn cố định chỉ chuyển khoảng 20%, đúng phần shard mới cần giữ.
8. `hash()` của chuỗi thay đổi giữa các lần chạy, nên cùng một khách sẽ được tìm ở shard khác.
9. Kế hoạch truy vấn và index, N+1, sức máy, replica cho lượng đọc, rồi partition.

</details>
