---
title: "Vì sao cần hàng đợi"
track: queue/core
level: L0
prereqs:
  - tracks/database/core/L1-junior/015-compare-engines
status: verified
scene3d: null
sources:
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageChannel.html  # kênh: bên gửi bỏ tin vào, bên nhận lấy ra, không cần biết nhau
  - https://www.rabbitmq.com/tutorials/tutorial-two-python  # đẩy việc tốn thời gian ra khỏi request web
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling  # hàng đợi san phẳng lúc cao điểm
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Chỉ ra phần nào của một request có thể làm sau.
- Giải thích hàng đợi giúp gì khi khách đến dồn dập.
- Tính số việc còn chờ qua từng phút khi biết lượng đến và sức làm.
- Nói được khi nào hàng đợi không cứu được hệ thống.

# Giải thích

Ở track `database/core`, chương trình gửi câu SQL rồi đứng chờ kết quả. Với việc nhanh thì ổn. Bài này nói về việc chậm, và về lúc có quá nhiều việc cùng đến.

Các ví dụ trong track viết bằng Python, chỉ cần đọc được biến, vòng lặp và hàm.

## 1. Request phải chờ những việc không cần chờ

Các con số dưới đây chỉ để minh họa. Khi bạn bấm "Đăng ký" trên một trang web, trình duyệt gửi một **request** (yêu cầu) tới máy chủ và chờ trả lời. Máy chủ làm ba việc:

| Việc | Mất | Người dùng cần kết quả ngay? |
|---|---|---|
| Lưu tài khoản | 0,02 giây | Có |
| Gửi thư chào mừng | 2 giây | Không, thư tới sau một phút cũng được |
| Tạo ảnh đại diện | 1 giây | Không |

Làm hết rồi mới trả lời thì người dùng chờ hơn 3 giây. Nếu máy chủ thư bị hỏng, việc đăng ký cũng hỏng theo, dù tài khoản chẳng liên quan gì tới thư.

## 2. Hàng đợi: ghi lại việc để làm sau

**Hàng đợi** (queue) là nơi giữ các việc chưa làm, vào trước ra trước. Mỗi việc ghi thành một **tin nhắn** (message), ví dụ "gửi thư chào tới an@example.com".

Máy chủ chỉ lưu tài khoản, bỏ hai tin nhắn vào hàng đợi, rồi trả lời ngay. Một chương trình khác lấy từng tin ra làm.

Giống như ở quán nước: người thu ngân ghi đơn, kẹp lên dây, rồi đón khách tiếp theo. Người pha chế lấy từng đơn xuống. Thu ngân không đứng chờ pha xong một ly mới nhận khách sau.

## 3. Lúc cao điểm

Hàng đợi còn một tác dụng nữa. Lượng việc đến thay đổi theo giờ, còn sức làm thì gần như cố định. Khi việc đến nhanh hơn sức làm, phần dư nằm chờ trong hàng thay vì bị từ chối. Qua giờ cao điểm, hàng vơi dần.

Điều kiện là **tính trung bình** thì sức làm phải lớn hơn lượng đến. Nếu lúc nào cũng thiếu người, hàng chỉ dài mãi.

## 4. Cái giá phải trả

- Việc được làm **sau**, không phải ngay. Người dùng có thể thấy "đã đăng ký" mà chưa có thư.
- Thêm một thứ phải chạy và phải trông: hàng đợi và chương trình xử lý.
- Lỗi xảy ra lúc người dùng đã đi rồi, nên phải có cách phát hiện và làm lại. Các bài L1 dạy phần này.

# Ví dụ

## Ví dụ mẫu (I Do): giờ cao điểm ở quán, `peak.py`

Quán làm được 40 đơn mỗi phút. Bình thường có 10–20 đơn, nhưng phút 3 và 4 có 80 và 60 đơn.

```python
arrivals = [20, 20, 80, 60, 20, 10, 10]  # đơn mới mỗi phút
capacity = 40                            # số đơn bếp làm được mỗi phút

waiting = 0
for minute, new in enumerate(arrivals, start=1):
    waiting += new
    done = min(waiting, capacity)
    waiting -= done
    print(f"phút {minute}: thêm {new}, làm {done}, còn chờ {waiting}")
```

Mỗi phút tôi làm ba bước: cộng đơn mới vào hàng, làm nhiều nhất có thể (`min`, vì không thể làm nhiều hơn số đang chờ), rồi trừ đi. Kết quả:

```text
phút 1: thêm 20, làm 20, còn chờ 0
phút 2: thêm 20, làm 20, còn chờ 0
phút 3: thêm 80, làm 40, còn chờ 40
phút 4: thêm 60, làm 40, còn chờ 60
phút 5: thêm 20, làm 40, còn chờ 40
phút 6: thêm 10, làm 40, còn chờ 10
phút 7: thêm 10, làm 20, còn chờ 0
```

- Phút 3: 80 đơn đến, làm được 40, 40 đơn chờ.
- Phút 4 hàng dài nhất: 60 đơn. Với 40 đơn mỗi phút, người cuối hàng chờ khoảng một phút rưỡi.
- Từ phút 5 lượng đến ít hơn sức làm nên hàng vơi, phút 7 thì hết.

Không đơn nào mất. Cũng quán đó mà không cho xếp hàng (`no_queue.py`), đơn không làm kịp thì từ chối:

```text
phút 1: thêm 20, làm 20, từ chối 0
phút 2: thêm 20, làm 20, từ chối 0
phút 3: thêm 80, làm 40, từ chối 40
phút 4: thêm 60, làm 40, từ chối 20
phút 5: thêm 20, làm 20, từ chối 0
phút 6: thêm 10, làm 10, từ chối 0
phút 7: thêm 10, làm 10, từ chối 0
tổng cộng từ chối 60 đơn
```

60 trên 220 đơn bị mất, dù phút 5 đến 7 bếp còn rảnh tay.

## Cùng làm (We Do): tách request

Một trang bán vé làm các việc sau khi khách bấm "Mua". Điền "ngay" hoặc "sau", kèm lý do:

1. Kiểm tra ghế còn trống và giữ ghế: ____, vì ____
2. Gửi vé bản PDF qua email: ____, vì ____
3. Trừ tiền: ____, vì ____
4. Cập nhật báo cáo doanh thu trong ngày: ____, vì ____

Gợi ý: khách cần biết điều gì trước khi rời trang?

Đáp án: (1) Ngay: hai người không được mua cùng một ghế. (2) Sau: vé tới chậm một phút vẫn dùng được. (3) Ngay: khách cần biết đã mua được chưa. Có hệ thống đưa cả bước này vào hàng đợi, khi đó trang phải hiện "đang xử lý" chứ không được báo "đã mua". (4) Sau: khách không quan tâm.

## Tự làm (You Do)

1. Tính trên giấy: mỗi phút 50 đơn đến, làm được 40, trong 4 phút. Còn chờ bao nhiêu ở mỗi phút? Kiểm tra bằng `you_do.py`:

```text
phút 1: thêm 50, làm 40, còn chờ 10
phút 2: thêm 50, làm 40, còn chờ 20
phút 3: thêm 50, làm 40, còn chờ 30
phút 4: thêm 50, làm 40, còn chờ 40
```

2. Ở câu 1, hàng đợi có cứu được quán không? Phải đổi điều gì?
3. Trong `peak.py`, tăng `capacity` lên 60. Hàng dài nhất còn bao nhiêu? Tính trước rồi mới chạy.
4. Chọn một ứng dụng bạn dùng hằng ngày. Kể một việc nó làm ngay và một việc có lẽ nó làm sau.

Đáp án câu 2 và 3 ở câu 5 và 6 của `quiz.md`.

# Lỗi hay gặp

1. **"Có hàng đợi thì hệ thống nhanh hơn."** Hàng đợi không làm việc nào nhanh hơn: thư vẫn mất 2 giây để gửi. Nó chỉ cho người dùng khỏi phải chờ. Nghĩ đúng: muốn làm nhanh hơn thì thêm người làm.
2. **"Hàng đợi chịu được mọi mức tải."** Khi lượng đến luôn lớn hơn sức làm, hàng dài mãi như câu 1 phần Tự làm. Nghĩ đúng: hàng đợi xử lý *đỉnh*, không xử lý *thiếu người*.
3. **"Đưa hết vào hàng đợi cho gọn."** Kiểm tra mật khẩu mà làm sau thì người dùng không đăng nhập được. Nghĩ đúng: việc nào mà câu trả lời phụ thuộc vào nó thì làm ngay.
4. **"Tin đã vào hàng là việc đã xong."** Nó mới được ghi lại. Nghĩ đúng: báo với người dùng "đang gửi thư", không báo "đã gửi".

# Tóm tắt

- Request chỉ nên chờ những việc mà câu trả lời cần tới; việc còn lại đưa vào hàng đợi.
- Hàng đợi giữ việc chưa làm, vào trước ra trước, dưới dạng tin nhắn.
- Lúc cao điểm, phần dư nằm chờ thay vì bị từ chối, miễn là trung bình vẫn làm kịp.
- Đổi lại: việc xong trễ hơn, thêm thứ phải trông, lỗi hiện ra muộn.

Bài tiếp theo: `002-producer-consumer` — viết bên gửi và bên nhận.
