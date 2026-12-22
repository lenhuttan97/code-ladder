---
title: "Dùng hàng đợi khi nào"
track: queue/core
level: L0
prereqs:
  - tracks/queue/core/L0-beginner/004-sync-vs-async
status: verified
scene3d: null
sources:
  - https://www.rabbitmq.com/tutorials/tutorial-two-python  # việc nặng, tốn thời gian; chia cho nhiều worker
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling  # khi nào hợp, khi nào không (cần trả lời nhanh)
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers  # việc độc lập thì chia được, việc phải theo thứ tự thì khó
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đi qua bốn câu hỏi để quyết định một việc có nên qua hàng đợi không.
- Kể ba loại việc hợp và ba loại việc không hợp, kèm lý do.
- Đề xuất cách đơn giản hơn khi hàng đợi là thừa.

# Giải thích

Bài 004 đo được cái lợi: người dùng bớt chờ. Bài này tập quyết định, vì thêm hàng đợi cũng là thêm một hệ thống phải chạy, phải theo dõi và có thể hỏng.

## 1. Ba loại việc hợp

- **Gửi đi rồi thôi**: email, tin nhắn SMS, thông báo. Chậm vì phụ thuộc máy chủ của người khác, và người dùng không cần kết quả ngay.
- **Xử lý nặng**: thu nhỏ ảnh, đổi định dạng video. Mỗi file độc lập với file khác, nên thêm worker là làm nhanh hơn.
- **Tổng hợp lớn**: báo cáo tháng, xuất file. Người dùng chấp nhận "sẽ gửi khi xong".

Điểm chung: chậm, làm sau được, làm lại được nếu hỏng.

## 2. Bốn câu hỏi

1. **Người dùng có cần kết quả để làm bước tiếp theo không?** Có thì làm ngay.
2. **Việc có đủ chậm, hoặc có lúc dồn dập không?** Không thì gọi thẳng cho đơn giản.
3. **Làm trễ vài giây tới vài phút có hại gì không?** Có hại thì đừng.
4. **Lỡ làm hai lần thì sao?** Khi có sự cố, một tin có thể được xử lý lại. Gửi trùng một lá thư thì phiền, trừ tiền hai lần thì nghiêm trọng. Nếu nghiêm trọng, phải thiết kế chống trùng trước (bài `009-idempotency`).

Câu 1 loại nhiều nhất nên hỏi trước.

## 3. Ba trường hợp không nên

- **Cần câu trả lời ngay**: đăng nhập, xem giá, tìm kiếm.
- **Việc nhanh và ít**: một trang nội bộ gửi 5 email mỗi ngày. Gọi thẳng, lỗi thì báo người dùng thử lại.
- **Các bước phải đúng thứ tự chặt chẽ và nhiều worker cùng làm**: "tạo đơn" rồi "hủy đơn" mà hai worker xử lý cùng lúc thì hủy có thể chạy trước. Có cách giải quyết, nhưng phải thiết kế riêng.

## 4. Những cách đơn giản hơn

| Tình huống | Thử trước |
|---|---|
| Việc chậm vì câu SQL chậm | Sửa câu SQL, thêm index |
| Việc cố định mỗi đêm | Lịch chạy (cron) |
| Ít việc, đã có cơ sở dữ liệu | Một bảng làm hàng đợi như bài 002 |
| Nhiều việc, nhiều máy, cần giao lại khi hỏng | RabbitMQ, Kafka hoặc dịch vụ tương tự |

# Ví dụ

Bài này không có mã nguồn. Mỗi ví dụ là một quyết định.

## Ví dụ mẫu (I Do): trang bán ảnh

Người dùng tải ảnh lên. Hệ thống phải lưu ảnh gốc, tạo ba cỡ nhỏ, và báo cho người theo dõi. Tôi xét từng việc:

| Việc | Cần kết quả ngay? | Chậm? | Trễ được? | Làm hai lần? | Quyết định |
|---|---|---|---|---|---|
| Lưu ảnh gốc | Có, phải biết đã nhận | Vừa | Không | — | Làm ngay |
| Tạo ba cỡ nhỏ | Không, hiện "đang xử lý" | Có | Có | Vô hại: ghi đè file cũ | Hàng đợi |
| Báo người theo dõi | Không | Có khi 10 nghìn người | Có | Hơi phiền | Hàng đợi, sau này thêm chống trùng |

Vì sao không đưa "lưu ảnh gốc" vào hàng đợi? Nếu bước này hỏng sau khi đã báo "xong", người dùng xóa ảnh trên máy và mất luôn. Tôi chỉ báo thành công khi thứ không làm lại được đã nằm yên trên đĩa.

Tin nhắn chứa đường dẫn ảnh, không chứa ảnh (bài 003).

## Ví dụ mẫu thứ hai (I Do): nói không

Yêu cầu: "Trang danh sách sản phẩm mất 4 giây, đưa vào hàng đợi cho nhanh."

Câu 1: người dùng cần danh sách để xem. Vậy là không hợp, dừng ở đây. Đưa vào hàng đợi thì họ vẫn chờ 4 giây, cộng thêm thời gian hỏi lại. Việc cần làm là tìm vì sao mất 4 giây; có lẽ câu SQL đọc cả bảng.

## Cùng làm (We Do): ứng dụng đặt đồ ăn

Khách bấm "Đặt". Điền vào bảng, rồi quyết định:

| Việc | Cần kết quả ngay? | Làm hai lần thì sao? | Quyết định |
|---|---|---|---|
| Kiểm tra quán còn mở | ____ | vô hại | ____ |
| Trừ tiền thẻ | ____ | ____ | ____ |
| Gửi hóa đơn qua email | ____ | ____ | ____ |
| Cộng điểm thưởng | ____ | ____ | ____ |

Gợi ý: với trừ tiền, nghĩ tới câu 4 trước.

Đáp án:

- Kiểm tra quán: cần ngay, làm ngay.
- Trừ tiền: khách cần biết đã trả được chưa; làm hai lần là mất tiền thật. Làm ngay là lựa chọn an toàn cho người mới. Hệ thống lớn có thể đưa vào hàng đợi, nhưng phải có chống trùng và hiện "đang xử lý".
- Hóa đơn: không cần ngay, trùng thì phiền; hàng đợi.
- Điểm thưởng: không cần ngay, nhưng cộng hai lần là sai số; hàng đợi, kèm chống trùng.

## Tự làm (You Do)

Với mỗi yêu cầu, đi qua bốn câu hỏi, quyết định, và nếu nói "không" thì đề xuất cách khác:

1. Trường học gửi giấy báo điểm PDF cho 3000 phụ huynh trong một buổi sáng.
2. Kiểm tra mã giảm giá khi khách gõ vào ô.
3. Mỗi 2 giờ sáng, xóa các file tạm cũ hơn 7 ngày.
4. Ứng dụng học từ vựng cho 20 người dùng, mỗi tuần gửi một email nhắc.

Đáp án ở câu 5 của `quiz.md`.

# Lỗi hay gặp

1. **"Hệ thống lớn đều dùng Kafka, nên dự án của mình cũng dùng."** Họ có lượng việc và đội ngũ để trông nó. Nghĩ đúng: bắt đầu bằng cách đơn giản nhất chạy được, đổi khi có con số cho thấy không đủ.
2. **"Trang chậm thì thêm hàng đợi."** Nếu người dùng cần kết quả thì họ vẫn chờ. Nghĩ đúng: tìm chỗ chậm rồi sửa chỗ đó.
3. **"Có hàng đợi thì việc chắc chắn chạy đúng một lần."** Sự cố có thể khiến tin bị xử lý lại hoặc bị mất, tùy cách cài đặt. Nghĩ đúng: hỏi câu 4 với từng việc.
4. **"Báo thành công trước cho người dùng vui, lưu sau."** Nghĩ đúng: lưu chắc phần không làm lại được, rồi mới báo.

# Tóm tắt

- Hợp: việc chậm, trễ được, làm lại được, như email, ảnh, báo cáo.
- Không hợp: cần trả lời ngay; việc nhanh và ít; thứ tự chặt chẽ mà chưa có thiết kế riêng.
- Bốn câu hỏi: cần kết quả ngay không, có chậm hoặc dồn dập không, trễ được không, làm hai lần thì sao.
- Thử cách đơn giản trước: sửa SQL, lịch chạy, một bảng làm hàng đợi.

Bài tiếp theo: `006-queue-vs-pubsub-vs-log` — ba kiểu kênh tin nhắn và cách chọn.
