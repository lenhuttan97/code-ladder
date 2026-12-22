# Quiz: Mở rộng quy mô

Trả lời mà không mở lại bài.

1. Ghép cách làm với triệu chứng: worker thread, nhiều bản sau load balancer, tách dịch vụ.
2. CPU 12% trên máy 8 nhân mà ứng dụng Node.js đã quá tải. Có thể không?
3. "Không giữ trạng thái" nghĩa là gì? Kể ba thứ hay vi phạm.
4. 600 yêu cầu mỗi giây, mỗi yêu cầu 5 ms CPU, giữ tải 60%. Cần mấy bản, gồm một bản dự phòng?
5. Tăng từ 1 lên 4 bản thì khách nhận 4 email mỗi ngày. Giải thích và sửa.
6. Cơ sở dữ liệu đang ở 95% CPU. Tăng số bản ứng dụng có giúp không?
7. Sticky session giải quyết gì và để lại vấn đề gì?
8. Nêu một lý do tốt và một lý do dở để tách microservice.

<details><summary>Đáp án gợi ý</summary>

1. Worker: việc tính nặng làm đứng event loop. Nhiều bản: quá nhiều yêu cầu hoặc cần chịu được máy hỏng. Tách dịch vụ: các phần cần phát hành hoặc mở rộng khác nhau.
2. Có. Một tiến trình dùng khoảng một nhân; 12,5% của 8 nhân là một nhân đầy.
3. Bản nào cũng trả lời được yêu cầu bất kỳ. Hay vi phạm: phiên đăng nhập, bộ đếm giới hạn, file ghi ở đĩa cục bộ.
4. Mỗi bản 1000 ÷ 5 × 0,6 = 120; 600 ÷ 120 = 5; cộng dự phòng thành 6.
5. Việc định kỳ chạy trong từng bản. Chuyển sang bộ lập lịch riêng hoặc lấy khóa chung.
6. Không, còn tệ hơn vì thêm kết nối và truy vấn. Sửa truy vấn, index, cache.
7. Khách luôn gặp đúng bản giữ dữ liệu của mình. Bản đó tắt thì mất dữ liệu, tải chia không đều.
8. Tốt: hai nhóm cần phát hành độc lập, hoặc một phần cần mở rộng riêng. Dở: "để chạy nhanh hơn" hoặc "vì mọi người đều làm".

</details>
