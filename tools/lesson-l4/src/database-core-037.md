title: "Ước lượng dung lượng: năm phép nhân trước khi mua máy"
+ https://sqlite.org/fileformat2.html  # page and cell layout
+ https://www.postgresql.org/docs/current/storage-page-layout.html  # 23-byte row header, 8 KB pages

# Mục tiêu

Sau bài này, người học làm được:

1. Đổi "số đơn mỗi ngày" thành số lần ghi mỗi giây lúc cao điểm.
2. Ước lượng dung lượng bảng, index, bản sao và bản sao lưu.
3. Tính số kết nối bận cùng lúc bằng định luật Little.
4. Kiểm tra ước lượng bằng dữ liệu mẫu và nói sai số nằm ở đâu.

# Giải thích

Bài 036 yêu cầu ghi ngưỡng xem lại bằng con số. Bài này chỉ cách có con số đó. Mục đích không phải là chính xác tới từng GB, mà là biết đáp án thuộc cỡ 10 GB, 1 TB hay 100 TB, vì ba cỡ đó dẫn tới ba thiết kế khác nhau.

## Từ mỗi ngày sang mỗi giây

Một ngày có 86 400 giây, làm tròn thành 100 000 để nhẩm. Một triệu việc mỗi ngày là khoảng 10–12 việc mỗi giây.

Người dùng không rải đều. Nhân với **hệ số cao điểm**: lấy từ số liệu cũ nếu có, còn không thì giả sử 5 đến 10.

## Dung lượng: hàng, chỗ trống, index, bản sao

```
bảng   = số hàng × byte mỗi hàng ÷ độ đầy trang
index  = số hàng × (byte khóa + con trỏ) ÷ độ đầy trang
tổng   = (bảng + các index) × số bản, gồm cả bản sao lưu
```

Bài 033 cho thấy trang ít khi đầy hẳn. Lấy 70% là một giả định an toàn.

## Kết nối: định luật Little

Số việc đang chạy cùng lúc = số việc đến mỗi giây × thời gian mỗi việc. 1000 truy vấn mỗi giây, mỗi truy vấn 5 ms, thì trung bình có 5 truy vấn đang chạy.

# Ví dụ

## Ví dụ mẫu (I Do): cửa hàng 200 000 đơn mỗi ngày

Các công thức nằm trong `estimate.py`:

@@code estimate.py

Áp dụng (`demo.py`):

@@code demo.py

@@out demo.py

Đọc kết quả như khi trình bày cho đội:

1. **Ghi rất ít.** 23 lần mỗi giây lúc cao điểm là việc nhẹ với một máy.
2. **Dữ liệu vừa phải.** 78 GB gồm cả index. Một máy chứa được.
3. **Sao lưu mới là phần lớn.** Hai bản chạy và bảy bản sao lưu đẩy tổng lên gần 700 GB. Bản sao lưu nén được, nên con số thật nhỏ hơn.
4. **Đọc là thứ cần để ý.** Khoảng 1200 truy vấn mỗi giây. Với 5 ms mỗi truy vấn, chỉ 6 kết nối bận. Một pool vài chục kết nối là đủ.

Kết luận: một máy chính, một bản sao đọc, chưa cần phân mảnh.

## Kiểm tra bằng dữ liệu mẫu

Con số 200 byte mỗi hàng là đoán. Tạo 100 000 hàng giống thật rồi đo (`check_with_sample.py`):

@@code check_with_sample.py

@@out check_with_sample.py

Ước lượng cao hơn số đo gần bốn lần. Lý do: số nguyên trong SQLite lưu gọn, địa chỉ mẫu ngắn, và hàng được thêm theo thứ tự nên trang gần đầy.

Đừng mang số 77 sang PostgreSQL. Ở đó mỗi hàng có thêm phần đầu 23 byte, và phiên bản cũ của hàng chiếm chỗ cho tới khi được dọn. Hãy đo trên đúng sản phẩm sẽ dùng, với dữ liệu giống thật nhất có thể.

## Cùng làm (We Do): ứng dụng nhắn tin

Một triệu người dùng mỗi ngày, mỗi người gửi 20 tin, mỗi tin 300 byte kể cả phần đầu. Hệ số cao điểm là 5. Điền vào chỗ trống, được phép làm tròn một ngày thành 100 000 giây:

```
Tin mỗi ngày:          ____
Ghi trung bình:        ____ /s
Ghi cao điểm:          ____ /s
Dữ liệu một năm:       ____ TB   (nhớ chia cho độ đầy trang 0.7)
```

Đáp án nhẩm: 20 triệu; 200/s; 1000/s; 20 triệu × 365 × 300 byte ≈ 2,2 TB, chia 0,7 thành khoảng 3,1 TB. Tính kỹ (`we_do.py`):

@@code we_do.py

@@out we_do.py

Số nhẩm sai chưa tới 15%, đủ để quyết định. Khác với cửa hàng, ở đây dữ liệu tăng 3 TB mỗi năm. Phân vùng theo tháng và chuyển tin cũ sang nơi rẻ hơn cần được bàn từ đầu.

## Tự làm (You Do)

1. Lúc cao điểm có 400 truy vấn mỗi giây, mỗi truy vấn 20 ms. Bao nhiêu kết nối bận?
2. Viết `days_until_full`: đĩa 500 GB, đã dùng 200 GB, mỗi ngày thêm một triệu hàng 300 byte, luôn chừa trống 20%. Còn bao nhiêu ngày?
3. Bảng log nhận 10 triệu dòng mỗi ngày, 150 byte mỗi dòng, giữ 30 ngày. Bảng ổn định ở cỡ nào?

Lời giải (`you_do.py`):

@@code you_do.py

@@out you_do.py

# Lỗi hay gặp

## 1. Lấy trung bình cả ngày

`misconception_average.py` có một giờ khuyến mãi:

@@code misconception_average.py

@@out misconception_average.py

Vì sao: trung bình 21/s che mất giờ có 500/s, tức gấp hơn 20 lần. Hệ thống sập đúng vào giờ bán được nhiều nhất. Sửa: thiết kế theo giờ cao điểm, và hỏi bộ phận kinh doanh về các đợt khuyến mãi.

## 2. Chỉ tính bảng, quên phần còn lại

Index, bản sao, bản sao lưu, WAL và chỗ trống để dựng lại index đều cần đĩa. Trong ví dụ mẫu, bảng 63 GB trở thành gần 700 GB. Sửa: dùng đủ công thức ở phần Giải thích.

## 3. Đặt pool thật lớn cho chắc

Có 6 truy vấn chạy cùng lúc mà mở 500 kết nối thì không nhanh hơn. Mỗi kết nối PostgreSQL là một tiến trình tốn bộ nhớ, và quá nhiều truy vấn chạy đồng thời làm chúng tranh nhau CPU. Sửa: tính bằng định luật Little, nhân thêm 2–3 lần dự phòng, rồi đo.

## 4. Đưa ra một con số không kèm giả định

"Cần 698 GB" nghe chính xác, nhưng không ai kiểm tra được. Sửa: viết "khoảng 700 GB, với 200 byte mỗi hàng, giữ 3 năm, 7 bản sao lưu". Khi giả định đổi, người khác tính lại được.

# Tóm tắt

- Một triệu việc mỗi ngày là khoảng 12 việc mỗi giây; nhân thêm hệ số cao điểm.
- Dung lượng = (bảng + index) ÷ độ đầy trang × số bản.
- Kết nối bận = truy vấn mỗi giây × thời gian mỗi truy vấn.
- Đo trên dữ liệu mẫu để sửa giả định về kích thước hàng.
- Con số luôn đi kèm giả định.

Bài tiếp theo: `038-capstone-teaching`, chọn một chủ đề của track và dạy lại cho người mới.
=====QUIZ
# Quiz: Ước lượng dung lượng

Trả lời mà không mở lại bài. Được dùng giấy bút.

1. 5 triệu lượt ghi mỗi ngày, hệ số cao điểm 8. Khoảng bao nhiêu lượt mỗi giây lúc cao điểm?
2. Viết lại công thức tính tổng dung lượng từ số hàng.
3. Vì sao phải chia cho độ đầy trang?
4. 2000 truy vấn mỗi giây, mỗi truy vấn 10 ms. Bao nhiêu truy vấn chạy cùng lúc? Nếu truy vấn chậm đi thành 100 ms thì sao?
5. Bảng 100 GB, index 40 GB, một bản chính, một bản sao đọc, 5 bản sao lưu đầy đủ. Tổng cộng bao nhiêu?
6. Trung bình cả ngày là 21 lượt/s. Vì sao con số này có thể gây sập hệ thống?
7. Bạn đo được 77 byte mỗi hàng trên SQLite. Vì sao không dùng số đó cho PostgreSQL?
8. Đồng nghiệp đặt pool 500 kết nối "cho chắc", trong khi tính ra chỉ 6 kết nối bận. Bạn góp ý gì?
9. Sửa câu sau cho đáng tin hơn: "Ba năm nữa cần 698 GB."

<details><summary>Đáp án gợi ý</summary>

1. Khoảng 5 000 000 ÷ 100 000 × 8 = 400/s. Tính kỹ là 463/s; cả hai đều được.
2. (số hàng × byte mỗi hàng + tổng các index) ÷ độ đầy trang × số bản, gồm bản sao và bản sao lưu.
3. Trang thường không đầy, vì tách trang và xóa hàng để lại chỗ trống.
4. 20; thành 200. Truy vấn chậm đi 10 lần thì số kết nối cần cũng tăng 10 lần, nên pool cạn.
5. 140 GB × 7 = 980 GB, trước khi nén bản sao lưu. Sai thường gặp: quên index hoặc quên bản sao.
6. Tải dồn vào giờ cao điểm. Một giờ có thể gấp 20 lần trung bình.
7. Cách lưu khác nhau: PostgreSQL có phần đầu 23 byte mỗi hàng, căn lề, và phiên bản hàng cũ.
8. Mỗi kết nối tốn bộ nhớ, nhiều truy vấn đồng thời tranh CPU. Đặt 2–3 lần số tính được rồi đo.
9. "Khoảng 700 GB, giả định 200 000 đơn/ngày, 200 byte/hàng, 2 bản chạy, 7 bản sao lưu chưa nén."

</details>
