title: "Mở rộng quy mô: từ một tiến trình tới nhiều máy"
+ https://nodejs.org/docs/latest/api/cluster.html
+ https://12factor.net/processes
+ https://12factor.net/concurrency

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt bốn cách mở rộng và biết mỗi cách chữa bệnh gì.
2. Chỉ ra trạng thái trong bộ nhớ cản trở việc chạy nhiều bản.
3. Ước lượng số bản cần chạy từ thời gian CPU mỗi yêu cầu.
4. Nói khi nào tách dịch vụ và khi nào chưa.

# Giải thích

Bài 020 chạy nhiều tiến trình bằng `cluster`, bài 028 chuẩn bị cho production. Giờ lưu lượng tăng gấp mười. Thêm gì, và ở đâu?

## Bốn cách, bốn bệnh

| Cách | Chữa | Không chữa |
|---|---|---|
| **Worker thread** | một việc tính nặng làm đứng event loop | quá nhiều yêu cầu nhẹ |
| **Cluster** | một máy nhiều nhân mà chỉ dùng một | máy hỏng |
| **Nhiều bản sau load balancer** | hết sức một máy, máy hỏng, triển khai không dừng | cơ sở dữ liệu là chỗ nghẽn |
| **Tách dịch vụ** | các phần cần mở rộng hoặc phát hành khác nhịp | code rối; nó còn làm rối thêm |

Trên nền tảng container, cách hay gặp là mỗi container một tiến trình và để nền tảng nhân số bản. Khi đó `cluster` thường không cần nữa.

## Điều kiện: không giữ trạng thái

Muốn chạy nhiều bản, mỗi bản phải thay thế được cho nhau. Giỏ hàng, phiên đăng nhập, bộ đếm nằm trong bộ nhớ của **một** bản thì yêu cầu kế tiếp có thể tới bản khác và không thấy. Hãy đưa chúng ra kho chung: cơ sở dữ liệu hoặc Redis.

# Ví dụ

## Ví dụ mẫu (I Do): giỏ hàng biến mất

`app.mjs` là cửa hàng nhận kho giỏ hàng từ bên ngoài. `balancer.mjs` là một load balancer chia lần lượt:

@@code balancer.mjs

`demo.mjs` chạy hai cửa hàng thật trên hai cổng, lần đầu mỗi bên giữ giỏ riêng, lần sau dùng chung:

@@out demo.mjs

1. Lan thêm trà ở `shop-1`, thêm sữa ở `shop-2`. Mỗi bên biết một nửa giỏ. Không có lỗi nào trong log, chỉ có khách hàng bực mình.
2. `shop-1` tắt thì mất luôn phần giỏ của nó.
3. Với kho chung, bản nào trả lời cũng như nhau, và một bản tắt thì khách không nhận ra.

Trong ví dụ, kho chung chỉ là một `Map` vì hai cửa hàng nằm cùng tiến trình. Khi chạy thật, đó là Redis hoặc cơ sở dữ liệu. Constructor nhận kho từ ngoài nên code cửa hàng không phải đổi.

Load balancer thử bản kế tiếp khi một bản không trả lời. Với yêu cầu **ghi**, thử lại như vậy chỉ an toàn khi yêu cầu lặp lại không gây hậu quả. Load balancer thật còn kiểm tra sức khỏe định kỳ để loại bản hỏng trước.

## Cần bao nhiêu bản?

@@code capacity.mjs

@@out capacity.mjs

Một tiến trình có 1000 ms CPU mỗi giây. Mỗi yêu cầu tốn 2 ms thì tối đa 500 yêu cầu, giữ tải ở 60% còn 300. Cộng thêm một bản dự phòng cho lúc triển khai hoặc hỏng.

Cùng lưu lượng, 20 ms CPU cần gấp 7 lần số bản. Tối ưu 20 ms xuống 5 ms thường rẻ hơn trả tiền cho 35 bản. Con số phải là thời gian **CPU**, không phải thời gian phản hồi: thời gian chờ cơ sở dữ liệu không chiếm event loop.

## Cùng làm (We Do): chọn thuốc theo triệu chứng

```
1. CPU 25% trên máy 4 nhân, phản hồi chậm dần khi đông:           ____
2. Mỗi lần xuất PDF, mọi người khác đứng 3 giây:                  ____
3. CPU máy chủ 10%, truy vấn SQL mất 2 giây:                      ____
4. Nhóm thanh toán phát hành mỗi tuần, nhóm báo cáo mỗi quý, chung một repo, hay chặn nhau: ____
```

Đáp án: (1) Một nhân đã đầy, vì 25% của 4 nhân là trọn một nhân: cluster hoặc nhiều bản. (2) Worker thread, hoặc đẩy vào hàng đợi (`queue/core#002`). (3) Không cách nào ở trên; sửa truy vấn hoặc index. Thêm bản chỉ làm cơ sở dữ liệu nghẽn hơn. (4) Ứng viên thật sự cho việc tách dịch vụ.

## Tự làm (You Do)

1. Liệt kê mọi biến ở mức module trong một ứng dụng của bạn. Biến nào là trạng thái phải chia sẻ? Biến nào chỉ là cache đọc được?
2. Đo thời gian CPU mỗi yêu cầu bằng `process.cpuUsage()` trước và sau 1000 yêu cầu, rồi tính số bản cho lưu lượng gấp mười.
3. Thêm vào `balancer.mjs` việc nhớ bản nào vừa hỏng và bỏ qua nó trong 5 giây. Viết test.

# Lỗi hay gặp

## 1. Giới hạn tần suất đếm trong bộ nhớ

@@code misconception_rate_limit.mjs

@@out misconception_rate_limit.mjs

Vì sao: mỗi bản có bộ đếm riêng, bốn bản cho qua gấp bốn. Sửa: đếm ở Redis, hoặc đặt giới hạn ở load balancer.

## 2. Việc định kỳ chạy ở mọi bản

@@code misconception_timer.mjs

@@out misconception_timer.mjs

Vì sao: `setInterval` trong ứng dụng chạy ở từng bản, khách nhận ba email. Sửa: một bộ lập lịch riêng, hoặc lấy khóa ở kho chung trước khi chạy (`Set` ở đây chỉ mô phỏng khóa đó). Khóa thật cần có hạn, phòng khi bản giữ khóa bị sập.

## 3. "Sticky session là đủ"

Ghim mỗi khách vào một bản giúp giỏ hàng không lạc. Nhưng bản đó tắt thì giỏ mất, và tải chia không đều. Dùng tạm được; kho chung mới là cách chữa.

## 4. Tách microservice để chạy nhanh hơn

Lời gọi hàm trở thành lời gọi mạng: chậm hơn và có thêm kiểu lỗi mới. Dữ liệu chung một giao dịch giờ nằm ở hai nơi. Sửa: giữ một ứng dụng chia module rõ ràng, chỉ tách phần có lý do cụ thể. `queue/core#018` nói về cách giữ dữ liệu khớp nhau khi đã tách.

# Tóm tắt

- Tìm chỗ nghẽn trước, chọn cách mở rộng sau.
- Worker cho việc tính nặng, nhiều bản cho nhiều yêu cầu, tách dịch vụ cho nhịp làm việc khác nhau.
- Chạy nhiều bản đòi hỏi trạng thái nằm ở kho chung.
- Số bản = lưu lượng × CPU mỗi yêu cầu ÷ mức tải mong muốn, cộng dự phòng.
- Bộ đếm, việc định kỳ và cache cục bộ là ba thứ hay hỏng khi tăng số bản.

Bài tiếp theo: `032-capstone-teaching`, dạy lại event loop.
=====QUIZ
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
