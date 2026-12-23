title: "Trade-off kiến trúc: monolith, monolith chia module, microservice"
+ https://martinfowler.com/bliki/MonolithFirst.html
+ https://martinfowler.com/articles/microservice-trade-offs.html
+ https://docs.oracle.com/en/java/javase/21/docs/api/jdk.httpserver/module-summary.html

# Mục tiêu

Sau bài này, người học làm được:

1. So ba kiểu kiến trúc bằng chi phí đo được, không bằng tên gọi.
2. Tính ảnh hưởng của một chuỗi dịch vụ lên độ sẵn sàng.
3. Giữ ranh giới module bên trong một ứng dụng.
4. Nêu điều kiện cụ thể để tách một phần ra thành dịch vụ.

# Giải thích

Bài 058 test từng mức, bài 059 đặt phân quyền cạnh dữ liệu. Câu hỏi còn lại là chia hệ thống thành mấy phần, và ranh giới nằm ở đâu.

## Ba lựa chọn

- **Monolith**: một ứng dụng, một lần triển khai, mọi phần gọi nhau tự do.
- **Monolith chia module**: vẫn một lần triển khai, nhưng mỗi module chỉ nói chuyện qua interface, và có bảng dữ liệu riêng.
- **Microservice**: mỗi phần là một tiến trình, triển khai riêng, có cơ sở dữ liệu riêng, nói chuyện qua mạng.

## Điều thật sự thay đổi

Từ lựa chọn thứ hai sang thứ ba, ranh giới giữ nguyên; thứ thay đổi là lời gọi hàm trở thành lời gọi mạng. Bạn **được** triển khai và mở rộng độc lập. Bạn **trả** bằng độ trễ, kiểu lỗi mới, và mất giao dịch chung.

# Ví dụ

## Ví dụ mẫu (I Do): đo cái giá của một lời gọi

`CallCost` hỏi giá sản phẩm theo hai cách: gọi phương thức, và gọi HTTP tới một máy chủ **trên cùng máy**.

@@code CallCost.java

@@out CallCost.java

Con số đo trên một máy (JDK 21):

```
in process: 1 ns, HTTP on one machine: 141,022 ns
```

0,14 mili giây nghe rất nhỏ. Giờ xét một trang danh sách 50 sản phẩm, code lấy giá từng cái trong vòng lặp: 7 ms trong cùng máy, và nếu mỗi vòng qua mạng nội bộ mất 1 ms thì thành 50 ms. Trước khi tách, vòng lặp đó miễn phí nên không ai để ý. Tách dịch vụ buộc phải thiết kế lại lời gọi: hỏi 50 giá trong một lần.

## Cái giá của chuỗi dịch vụ

@@code Availability.java

@@out Availability.java

Mỗi dịch vụ chạy tốt 99,9% thời gian. Một yêu cầu phải đi qua 20 dịch vụ nối tiếp thì hỏng khoảng 14 giờ mỗi tháng, dù không dịch vụ nào tệ đi. Cách giảm: bớt phụ thuộc đồng bộ, dùng bản sao dữ liệu cục bộ, hoặc chuyển qua hàng đợi.

Phép tính giả định các dịch vụ hỏng độc lập. Thực tế chúng hay hỏng cùng nhau, nên hãy coi đây là ước lượng.

## Ranh giới không cần mạng

@@code ModularShop.java

@@out ModularShop.java

`OrdersModule` chỉ biết `Stock`. Ngày nào kho cần tách ra, bạn viết một bản cài đặt gọi HTTP và phần đặt hàng giữ nguyên. Ngược lại, nếu hôm nay `OrdersModule` đọc thẳng bảng của kho thì tách thành dịch vụ cũng không gỡ được mối nối đó.

Để ranh giới không mòn dần, hãy cho máy canh: package riêng với class không `public`, JPMS (bài 050), hoặc một test kiến trúc.

## Cùng làm (We Do): câu trả lời bị mất

Dịch vụ đơn hàng gọi dịch vụ kho "trừ 2". Kho trừ xong, nhưng câu trả lời mất trên đường. Bên gọi thử lại.

@@code LostReply.java

Dự đoán hai con số trước khi xem:

@@out LostReply.java

```
Trong monolith, chuyện này có xảy ra không?   ____
Vì sao mã đơn giải quyết được?                ____
Ai phải nhớ mã đơn đã xử lý, và nhớ ở đâu?    ____
```

Đáp án: không, vì hai việc nằm trong một giao dịch, cùng xong hoặc cùng hủy; lần thứ hai có cùng mã nên bị bỏ qua (**idempotent**); dịch vụ kho, trong cơ sở dữ liệu, cùng giao dịch với việc trừ kho, chứ không phải trong một `Set` ở bộ nhớ.

## Khi nào nên tách?

Tách khi trả lời "có" cho ít nhất một câu, kèm bằng chứng:

1. Hai nhóm thường xuyên chặn nhau lúc phát hành?
2. Một phần cần tài nguyên khác hẳn, ví dụ xử lý video cần GPU?
3. Một phần phải sống khi phần còn lại chết?
4. Có yêu cầu pháp lý buộc cô lập dữ liệu?

"Code đang rối" không nằm trong danh sách. Tách một mớ rối tạo ra mớ rối có thêm mạng ở giữa.

## Tự làm (You Do)

1. Một yêu cầu gọi 5 dịch vụ, mỗi dịch vụ 99,95%. Tính độ sẵn sàng. Nếu ba trong năm chuyển sang hàng đợi thì sao?
2. Chọn một ứng dụng của bạn, vẽ các module và đánh dấu mọi chỗ module này đọc bảng của module kia. Sửa một chỗ thành lời gọi qua interface.
3. Viết bản ghi quyết định nửa trang: giữ monolith, chia module, hay tách một phần. Gồm bằng chứng, cái giá chấp nhận, điều kiện xem lại.

Bài 1: 0,9995⁵ ≈ 99,75%; còn hai dịch vụ đồng bộ thì khoảng 99,90%, chưa tính bản thân hàng đợi.

# Lỗi hay gặp

## 1. Bắt đầu bằng 12 microservice

Ranh giới đúng chỉ lộ ra sau khi hiểu nghiệp vụ. Dời ranh giới giữa hai module là một lần refactor; giữa hai dịch vụ là di chuyển dữ liệu, đổi API và phối hợp hai nhóm. Sửa: chia module trước.

## 2. Nhiều dịch vụ, một cơ sở dữ liệu chung

Đổi một cột phải triển khai cùng lúc năm dịch vụ. Bạn trả giá của microservice mà không nhận được sự độc lập. Sửa: mỗi dịch vụ sở hữu dữ liệu của mình.

## 3. Dùng class chung giữa các dịch vụ

Thư viện `common-model` chứa mọi DTO khiến các dịch vụ phải nâng cấp cùng nhau. Sửa: mỗi bên khai báo phần mình cần, và có contract test (bài 058).

## 4. Bê kiến trúc của công ty lớn về

Họ có hàng trăm nhóm và cả đội lo nền tảng. Sửa: so với số người và lưu lượng của **mình**.

# Tóm tắt

- Lời gọi mạng đắt hơn lời gọi hàm nhiều bậc, và có thể hỏng nửa chừng.
- Chuỗi đồng bộ nhân các xác suất hỏng lại với nhau.
- Ranh giới tốt có thể nằm trong một tiến trình.
- Thử lại cần mã định danh để không làm hai lần.
- Tách khi có bằng chứng về phát hành, tài nguyên, độ sẵn sàng hoặc pháp lý.

Bài tiếp theo: `061-capstone-teaching`, dạy lại một ý khó của Java.
=====QUIZ
# Quiz: Trade-off kiến trúc

Trả lời mà không mở lại bài.

1. Monolith chia module khác microservice ở điểm nào, giống ở điểm nào?
2. Vòng lặp lấy giá 50 sản phẩm chạy tốt trong monolith. Sau khi tách dịch vụ giá, điều gì xảy ra? Sửa thế nào?
3. Yêu cầu đi qua 10 dịch vụ, mỗi cái 99,9%. Ước lượng độ sẵn sàng.
4. Bên gọi không nhận được câu trả lời. Nó biết chắc điều gì về việc đã làm hay chưa?
5. Vì sao danh sách mã đơn đã xử lý không nên nằm trong bộ nhớ?
6. Năm dịch vụ dùng chung một cơ sở dữ liệu. Vấn đề là gì?
7. "Code rối quá, tách microservice đi." Phản biện.
8. Nêu hai lý do chính đáng để tách một phần thành dịch vụ riêng.

<details><summary>Đáp án gợi ý</summary>

1. Giống: ranh giới rõ, nói chuyện qua interface, dữ liệu riêng. Khác: một tiến trình và một lần triển khai, so với nhiều tiến trình qua mạng.
2. 50 lời gọi mạng nối tiếp, độ trễ cộng dồn. Đổi API để hỏi nhiều sản phẩm trong một lần.
3. 0,999¹⁰ ≈ 99,0%, khoảng 7 giờ mỗi tháng.
4. Không biết gì chắc: có thể đã làm, có thể chưa. Vì vậy cần thử lại an toàn.
5. Khởi động lại là mất, và nhiều bản chạy song song không thấy nhau. Phải lưu cùng giao dịch với thay đổi.
6. Các dịch vụ dính nhau qua lược đồ, phải thay đổi và triển khai cùng nhau.
7. Ranh giới chưa rõ thì tách ra vẫn dính, và có thêm lỗi mạng. Chia module trước.
8. Hai nhóm chặn nhau khi phát hành; một phần cần tài nguyên khác hẳn; một phần phải sống độc lập; yêu cầu cô lập dữ liệu (hai ý bất kỳ).

</details>
