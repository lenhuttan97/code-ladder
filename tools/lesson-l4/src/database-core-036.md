title: "Chọn cơ sở dữ liệu: loại trừ trước, so sánh sau"
+ https://www.postgresql.org/docs/current/mvcc-intro.html
+ https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/  # default snapshots can lose recent writes
+ https://sqlite.org/wal.html  # one writer at a time

# Mục tiêu

Sau bài này, người học làm được:

1. Viết yêu cầu thành những câu kiểm chứng được, không phải tính từ như "nhanh" hay "mạnh".
2. Loại các lựa chọn không đạt yêu cầu bắt buộc, kèm lý do.
3. Kiểm tra một nỗi lo bằng thí nghiệm nhỏ.
4. Viết bản ghi quyết định nửa trang, có điều kiện để xem lại.

# Giải thích

Bài 035 so ba mô hình dữ liệu trên giấy. Giờ bạn phải chọn thật, và sau này phải giải thích lựa chọn đó cho người đến sau.

## Yêu cầu bắt buộc loại nhanh hơn điểm số

Nhiều đội lập bảng chấm điểm 10 tiêu chí rồi cộng lại. Cách này che mất chuyện quan trọng: một điểm 0 ở yêu cầu bắt buộc không thể bù bằng điểm 10 ở chỗ khác. Hãy làm hai bước:

1. **Loại trừ** bằng yêu cầu bắt buộc.
2. **So sánh** những gì còn lại bằng chi phí vận hành và hiểu biết của đội.

## Bốn câu hỏi loại được nhiều nhất

1. Có được phép chạy một máy chủ riêng không? Ứng dụng trên điện thoại thì không.
2. Có nhiều máy cùng ghi không?
3. Dữ liệu có quan hệ chéo và cần giao dịch không?
4. Mất vài giây dữ liệu cuối có chấp nhận được không?

## Mặc định hợp lý

Nếu sau bước loại trừ vẫn còn vài lựa chọn, hãy lấy cơ sở dữ liệu quan hệ mà đội đang vận hành. Thêm một hệ mới nghĩa là thêm một thứ phải sao lưu, nâng cấp, giám sát và có người trực. Lợi ích phải lớn hơn khoản đó.

# Ví dụ

## Ví dụ mẫu (I Do): ba bài toán

`requirements.py` ghi yêu cầu thành dữ liệu và trả về lý do loại từng lựa chọn:

@@func requirements.py Needs,evaluate

@@code demo.py

@@out demo.py

Đọc kết quả:

- **Ghi chú trên điện thoại**: chỉ SQLite chạy ngay trong ứng dụng.
- **Cửa hàng, ba máy web**: ba máy phải ghi vào cùng một nơi, nên file trên một máy không hợp. PostgreSQL và MySQL cùng qua vòng này. Đội quen cái nào thì chọn cái đó.
- **Cache trang sản phẩm**: bốn lựa chọn còn lại. Mất cache thì tính lại được, nên Redis hợp. Nhưng nếu PostgreSQL đã có sẵn và đủ nhanh, bắt đầu bằng nó cũng đúng.

Lý do "drop" quan trọng hơn chữ "keep". Khi yêu cầu đổi, bạn biết ngay lý do nào không còn đứng vững.

## Kiểm tra nỗi lo bằng thí nghiệm

"SQLite không chịu được nhiều người dùng." Câu này đúng tới đâu? `sqlite_writers.py` mở hai kết nối, một bên đang ghi dở:

@@code sqlite_writers.py

@@out sqlite_writers.py

Trong lúc bên kia ghi, bên này vẫn **đọc** được. Chỉ có **ghi** cùng lúc là không. Ở đây `timeout=0` để thấy lỗi ngay; bình thường kết nối chờ một chút rồi ghi tiếp.

Một lần ghi thường tốn vài mili giây trở xuống, nên xếp hàng vẫn đủ cho nhiều ứng dụng. Trang chính thức của SQLite nói website dưới 100 000 lượt xem mỗi ngày thường chạy tốt với nó. Nỗi lo đúng phải viết là: "chúng ta có nhiều máy cùng ghi" hoặc "các lần ghi dài và chồng lên nhau".

## Cùng làm (We Do): bản ghi quyết định

Một trang đặt lịch phòng khám, hai máy web, 3000 lịch hẹn mỗi ngày, đội đã vận hành PostgreSQL hai năm. Hoàn thành bản ghi:

```
Quyết định: dùng ____
Bối cảnh: 2 máy web cùng ghi; 3000 lịch/ngày; không được đặt trùng giờ.
Đã loại:
  - SQLite, vì ____
  - Document store, vì ____
Cái giá chấp nhận: ____
Xem lại khi: ____
```

Gợi ý: "không được đặt trùng giờ" cần cơ sở dữ liệu làm gì? Điều kiện xem lại phải là con số.

Đáp án tham khảo:

```
Quyết định: dùng PostgreSQL.
Bối cảnh: 2 máy web cùng ghi; 3000 lịch/ngày; không được đặt trùng giờ.
Đã loại:
  - SQLite, vì hai máy phải ghi vào cùng một file.
  - Document store, vì cần ràng buộc chống trùng và quan hệ bác sĩ, phòng, lịch hẹn.
Cái giá chấp nhận: phải vận hành một máy chủ, có sao lưu và bản dự phòng.
Xem lại khi: truy vấn đặt lịch vượt 200 ms ở p95, hoặc dữ liệu vượt 500 GB.
```

3000 lịch mỗi ngày là chưa tới một lần ghi mỗi giây, kể cả giờ cao điểm. Hiệu năng không phải yếu tố quyết định ở đây.

## Tự làm (You Do)

Tự trả lời bốn câu hỏi cho mỗi trường hợp, rồi so với `you_do.py`:

1. Máy tính tiền trong một cửa hàng, mạng hay mất.
2. Trang đặt vé, năm máy web.
3. Phiên đăng nhập; mất thì người dùng đăng nhập lại.
4. Viết bản ghi quyết định cho dự án gần nhất của bạn, gồm cả điều kiện xem lại.

@@code you_do.py

@@out you_do.py

Trường hợp 3 còn bốn lựa chọn. Đó là lúc bước so sánh bắt đầu: phiên đăng nhập đọc rất nhiều và tự hết hạn, mà Redis có sẵn việc hết hạn theo khóa. Nếu đội chưa có Redis, một bảng `sessions` trong PostgreSQL vẫn chạy được.

# Lỗi hay gặp

## 1. Chọn theo quy mô tưởng tượng

"Sau này có 10 triệu người dùng" nên dựng cụm phân tán ngay từ đầu. Cái giá trả ngay hôm nay: vận hành khó, mất `JOIN`, đội phải học lại. Sửa: ước lượng tải thật (bài 037), ghi ngưỡng xem lại vào bản quyết định.

## 2. "Nhanh hơn" mà không nói nhanh ở việc gì

Benchmark trên blog dùng dữ liệu, phần cứng và truy vấn khác bạn. Sửa: viết ba truy vấn quan trọng nhất của mình rồi đo với dữ liệu có kích thước giống thật.

## 3. Dùng Redis làm nơi lưu duy nhất cho dữ liệu không được mất

Cấu hình mặc định của Redis chụp dữ liệu xuống đĩa theo chu kỳ, nên sập máy có thể mất những lần ghi sau lần chụp cuối. Bật AOF giảm rủi ro này, và phải bật có chủ ý. Sửa: giữ bản gốc ở cơ sở dữ liệu chính, Redis chỉ giữ thứ dựng lại được.

## 4. Để file SQLite trên ổ mạng cho nhiều máy dùng chung

Tài liệu SQLite khuyên không làm vậy: khóa file trên hệ thống file mạng thường không đáng tin, và có thể làm hỏng dữ liệu. Sửa: nhiều máy cùng ghi thì dùng cơ sở dữ liệu có máy chủ.

# Tóm tắt

- Loại trừ bằng yêu cầu bắt buộc trước, so sánh sau.
- Bốn câu hỏi: có máy chủ không, mấy máy ghi, có quan hệ và giao dịch không, mất dữ liệu cuối được không.
- Lựa chọn mặc định là cơ sở dữ liệu quan hệ mà đội đã biết vận hành.
- Nỗi lo nào cũng nên viết thành câu kiểm tra được, rồi thử.
- Bản ghi quyết định gồm lý do loại, cái giá chấp nhận và ngưỡng xem lại.

Bài tiếp theo: `037-capacity-planning`, tính ra những con số để đặt các ngưỡng đó.
=====QUIZ
# Quiz: Chọn cơ sở dữ liệu

Trả lời mà không mở lại bài.

1. Vì sao loại trừ bằng yêu cầu bắt buộc nên làm trước khi chấm điểm?
2. Kể lại bốn câu hỏi giúp loại nhanh nhất.
3. Ứng dụng ghi chú chạy trên điện thoại, không cần mạng. Bạn chọn gì, và loại PostgreSQL vì lý do nào?
4. Hai kết nối cùng mở một file SQLite ở chế độ WAL. Kết nối A đang ghi dở. Kết nối B đọc được không? Ghi được không?
5. Sửa câu này thành một yêu cầu kiểm chứng được: "Cơ sở dữ liệu phải thật nhanh."
6. Đội đang dùng PostgreSQL muốn thêm MongoDB cho một tính năng nhỏ. Nêu ba khoản chi phí hay bị quên.
7. Một đội lưu đơn hàng chỉ trong Redis với cấu hình mặc định. Chuyện gì xảy ra khi máy sập?
8. Bản ghi quyết định cần những phần nào để người đến sau dùng được?
9. "Ta sẽ có 10 triệu người dùng nên phải dùng cụm phân tán ngay." Bạn trả lời thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Điểm cao ở tiêu chí khác không bù được một yêu cầu bắt buộc bị hỏng, nhưng tổng điểm lại che điều đó.
2. Có chạy máy chủ được không; có nhiều máy cùng ghi không; có quan hệ và giao dịch không; mất vài giây dữ liệu cuối được không.
3. SQLite, vì nó chạy ngay trong ứng dụng. PostgreSQL cần một tiến trình máy chủ.
4. Đọc được. Ghi thì phải chờ, hoặc nhận `database is locked` khi hết thời gian chờ. Sai thường gặp: cho rằng cả đọc cũng bị chặn.
5. Ví dụ: "tìm đơn theo khách trả về dưới 50 ms ở p95, với 200 triệu đơn và 1000 truy vấn mỗi giây".
6. Sao lưu và phục hồi, giám sát và trực sự cố, nâng cấp phiên bản, đào tạo đội, đồng bộ dữ liệu giữa hai hệ (ba ý bất kỳ).
7. Có thể mất những lần ghi sau lần chụp cuối xuống đĩa.
8. Quyết định, bối cảnh có con số, lựa chọn đã loại kèm lý do, cái giá chấp nhận, điều kiện xem lại.
9. Hỏi tải thật hôm nay và tốc độ tăng, ước lượng xem một máy chịu được tới đâu, rồi ghi ngưỡng để xem lại.

</details>
