title: "Chiến lược kiểm thử: chọn mức test cho từng rủi ro"
+ https://martinfowler.com/articles/practical-test-pyramid.html
+ https://martinfowler.com/bliki/ContractTest.html

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt test unit, integration và contract bằng rủi ro mà mỗi loại bắt được.
2. Viết một bộ kiểm tra chạy cho cả bản giả lẫn bản thật.
3. Quyết định số lượng test ở mỗi mức cho một hệ thống.
4. Nhận ra test xanh mà không bảo vệ gì.

# Giải thích

Bài 035 viết unit test bằng JUnit. Khi hệ thống có cơ sở dữ liệu, dịch vụ khác và hàng đợi, câu hỏi đổi thành: test cái gì, ở mức nào?

## Ba mức, ba loại rủi ro

| Mức | Bắt được | Không bắt được | Tốc độ |
|---|---|---|---|
| **Unit** | sai quy tắc nghiệp vụ | hai phần hiểu nhau sai | mili giây |
| **Integration** | sai SQL, sai cấu hình, sai định dạng HTTP | mọi trường hợp lẻ | giây |
| **Contract** | bản giả khác bản thật; bên gọi và bên phục vụ hiểu khác nhau | lỗi nghiệp vụ | mili giây tới giây |

Nhiều test unit, ít hơn ở integration, vài test đi hết hệ thống. Lý do không phải vì hình kim tự tháp đẹp: test càng rộng càng chậm và khi đỏ càng khó biết hỏng ở đâu.

## Bản giả là một lời hứa

Unit test dùng bản giả thay cho dịch vụ thật. Nó chỉ đáng tin khi bản giả cư xử **giống** bản thật. **Contract test** kiểm tra đúng điều đó: cùng một bộ câu hỏi, chạy cho cả hai.

# Ví dụ

Cửa hàng hỏi dịch vụ kho còn bao nhiêu hàng. JUnit không có sẵn trong JDK, nên để chạy không cần tải gì, các test ở đây là chương trình `main` với `assert` (`java -ea`). Trong dự án thật, dùng JUnit như bài 035.

## Ví dụ mẫu (I Do): một interface, hai bản cài đặt

@@code StockSource.java

Dòng Javadoc là **hợp đồng**: sản phẩm lạ thì trả 0, hỏng thì ném `IOException`. Bản giả và bản thật:

@@code FakeStockSource.java

@@code HttpStockSource.java

Quy tắc nghiệp vụ chỉ biết interface:

@@code Checkout.java

**Mức unit**: nhiều trường hợp, kể cả lúc dịch vụ sập, không cần mạng.

@@code CheckoutTest.java

**Mức contract**: `check` hỏi cùng những câu cho cả hai bản. Bản thật nói chuyện với một máy chủ HTTP nhỏ dựng ngay trong test.

@@code StockSourceContractTest.java

Khi viết bài này, contract test đã bắt được một lỗi thật. `URLEncoder` đổi dấu cách thành `+`, còn máy chủ trong test đọc `+` là dấu cộng, nên `"green tea"` không tìm thấy. Mọi unit test vẫn xanh, vì bản giả không biết gì về URL. Đó là lý do có dòng `.replace("+", "%20")`.

Trong hệ thống thật, máy chủ trong test cũng là một bản giả của dịch vụ kho. Muốn chắc hơn, nhóm kho phải chạy bộ hợp đồng này trên dịch vụ của họ, hoặc hai bên dùng chung công cụ như Pact.

## Cùng làm (We Do): bản giả nói dối

@@code WrongFake.java

@@out WrongFake.java

```
Bản giả này vi phạm dòng nào của hợp đồng?            ____
Hậu quả nếu lập trình viên tin nó:                    ____
Test nào phát hiện được, chỉ cần thêm một dòng?       ____
```

Đáp án: "sản phẩm lạ trả 0"; họ sẽ thêm code bắt `NullPointerException` cho một chuyện không bao giờ xảy ra ở bản thật; gọi `check(new Fake(...))` trong contract test.

## Chọn mức test cho một hệ thống

Với mỗi rủi ro, hỏi: mức **thấp nhất** nào vẫn bắt được?

| Rủi ro | Mức |
|---|---|
| Giảm giá 20% làm tròn sai | unit |
| Câu SQL thiếu điều kiện | integration với cơ sở dữ liệu thật trong container |
| Dịch vụ kho đổi tên trường JSON | contract |
| Khách đăng nhập, đặt hàng, thanh toán được | một hai test đi hết hệ thống |
| Nút bấm bị che trên điện thoại | xem bằng mắt hoặc test trình duyệt |

## Tự làm (You Do)

1. Thêm trường hợp máy chủ trả lời chậm hơn 2 giây vào contract test. `Checkout` trả về gì?
2. Dịch vụ kho trả `"3 items"` thay vì `"3"`. `HttpStockSource` phản ứng thế nào? Có đúng hợp đồng không? Sửa và thêm test.
3. Lấy một dự án của bạn, liệt kê năm lỗi gần nhất tới tay người dùng. Mỗi lỗi, mức test thấp nhất nào bắt được?

Gợi ý bài 2: `parseInt` ném `NumberFormatException`, không phải `IOException`, nên lọt qua `catch` của `Checkout` và làm hỏng cả yêu cầu. Đổi nó thành `IOException` ngay trong `HttpStockSource`.

# Lỗi hay gặp

## 1. Mock mọi thứ rồi kiểm tra rằng mock được gọi

`verify(repository).save(order)` lặp lại đúng dòng code vừa viết. Đổi cách cài đặt thì test đỏ dù kết quả đúng. Sửa: kiểm tra kết quả quan sát được; dùng bản giả có trạng thái.

## 2. Thay cơ sở dữ liệu thật bằng một loại khác cho nhanh

Test chạy trên H2, production chạy PostgreSQL. Câu SQL qua test rồi hỏng khi triển khai. Sửa: chạy đúng sản phẩm, đúng phiên bản trong container, ví dụ bằng Testcontainers.

## 3. Dùng test đi hết hệ thống cho mọi trường hợp lẻ

500 kịch bản trình duyệt chạy 40 phút, mỗi ngày đỏ ngẫu nhiên vài cái, và mọi người học cách bỏ qua. Sửa: đẩy trường hợp lẻ xuống unit, giữ vài luồng chính.

## 4. Chạy theo phần trăm coverage

Coverage cho biết dòng nào **đã chạy**, không cho biết có ai **kiểm tra** kết quả hay không. Sửa: dùng nó để tìm vùng chưa được đụng tới, không dùng làm mục tiêu.

# Tóm tắt

- Mỗi mức test bắt một loại lỗi khác nhau; chọn mức thấp nhất bắt được rủi ro.
- Bản giả chỉ đáng tin khi cùng qua một bộ contract test với bản thật.
- Cơ sở dữ liệu trong test phải cùng loại với production.
- Coverage chỉ ra chỗ thiếu, không chứng minh chỗ đủ.

Bài tiếp theo: `059-security-basics`, những rủi ro mà test nghiệp vụ không nhìn thấy.
=====QUIZ
# Quiz: Chiến lược kiểm thử

Trả lời mà không mở lại bài.

1. Unit, integration, contract: mỗi loại bắt được lỗi gì mà hai loại kia dễ bỏ sót?
2. Mọi unit test xanh nhưng hai dịch vụ không nói chuyện được với nhau. Vì sao có thể xảy ra?
3. Contract test chạy cùng bộ câu hỏi cho những gì? Mục đích?
4. Bản giả trả `null` cho sản phẩm lạ, bản thật trả 0. Hậu quả là gì?
5. Xếp mức test cho: làm tròn tiền, câu SQL có `JOIN`, luồng thanh toán từ đầu tới cuối.
6. Vì sao test trên H2 không đủ khi production dùng PostgreSQL?
7. Dự án đạt 95% coverage mà vẫn nhiều lỗi. Giải thích.
8. `verify(mock).save(order)` có vấn đề gì? Thay bằng gì?

<details><summary>Đáp án gợi ý</summary>

1. Unit: quy tắc nghiệp vụ và trường hợp lẻ. Integration: SQL, cấu hình, định dạng thật. Contract: hai bên hiểu khác nhau, bản giả khác bản thật.
2. Unit test dùng bản giả, và bản giả không giống dịch vụ thật.
3. Cho bản giả và bản thật, để biết bản giả đáng tin.
4. Lập trình viên xử lý một tình huống không có thật và bỏ sót tình huống có thật.
5. Unit; integration với cơ sở dữ liệu thật; một test đi hết hệ thống.
6. Cú pháp, kiểu dữ liệu, khóa và kế hoạch truy vấn khác nhau.
7. Coverage chỉ nói dòng đã chạy, không nói kết quả có được kiểm tra hay không.
8. Nó kiểm tra cách cài đặt thay vì kết quả. Dùng bản giả có trạng thái rồi kiểm tra trạng thái sau cùng.

</details>
