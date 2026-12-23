title: "Mini-project: báo cáo tối ưu hiệu năng"
+ https://docs.oracle.com/en/java/javase/21/docs/specs/man/jfr.html
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/StringBuilder.html

# Mục tiêu

Sau bài này, người học làm được:

1. Tự đi hết quy trình tối ưu trên một chương trình chưa từng thấy.
2. Tìm ra độ phức tạp từ số đo ở nhiều kích thước dữ liệu.
3. Viết báo cáo một trang mà người khác lặp lại được.
4. Nêu trung thực phần không cải thiện và phần chưa kiểm tra.

# Giải thích

Bài 056 dẫn bạn từng bước. Lần này bạn tự làm. Chương trình xuất hóa đơn ra CSV: bỏ hóa đơn trùng, in từng dòng, in tổng ở cuối. Kết quả đúng, và chậm dần khi khách hàng lớn lên.

## Đề bài

- Input: danh sách `Invoice`, có một số cái bị gửi hai lần.
- Output phải **giống từng ký tự** với `SlowExporter`.
- Mục tiêu: 8000 hóa đơn dưới 10 ms sau khi nóng máy.
- Nộp: code, bảng số đo, bản ghi JFR trước và sau, báo cáo một trang.

@@code Demo.java

@@out Demo.java

## Đo ở nhiều kích thước

Một con số không cho biết độ phức tạp. Đo ở n, 2n, 4n:

- thời gian tăng gấp đôi: O(n);
- tăng gấp bốn: O(n²).

Cách này tìm ra vấn đề sẽ xảy ra với khách hàng lớn, dù hôm nay chưa ai kêu.

# Ví dụ

## Ví dụ mẫu (I Do): mở đầu báo cáo

Chương trình cần cải thiện:

@@code SlowExporter.java

Số đo ban đầu (`Measure.java`, tốt nhất trong 5 vòng, JDK 21):

```
 2,000 invoices: slow    12.8 ms
 4,000 invoices: slow    21.5 ms
 8,000 invoices: slow    87.2 ms
```

Từ 4000 lên 8000, thời gian tăng gấp bốn. Từ 2000 lên 4000 thì chưa tới gấp đôi, vì ở kích thước nhỏ, phần tuyến tính (`String.format`) còn lấn át. Viết trong báo cáo:

> **Hiện trạng.** Xuất 8000 hóa đơn mất 87 ms. Gấp đôi dữ liệu làm thời gian tăng khoảng bốn lần ở mức này, tức có một phần O(n²). Khách hàng lớn nhất hiện có 60 000 hóa đơn; ngoại suy ra khoảng 5 giây.

Đoạn này có con số, có cách suy luận, và nối tới hậu quả với người dùng. "Code chạy chậm, cần tối ưu" thì không có gì trong ba thứ đó.

## Cùng làm (We Do): lập bảng nghi phạm

Đọc code và điền **trước** khi profile:

| Dòng | Nghi vấn | Độ phức tạp | Đoán % |
|---|---|---|---|
| `unique.contains(invoice)` | ____ | ____ | ____ |
| `csv += ...` | ____ | ____ | ____ |
| `String.format(...)` | ____ | ____ | ____ |
| `Long total` | ____ | ____ | ____ |

Đáp án cho ba cột đầu: duyệt list, O(n²); chép lại cả chuỗi mỗi vòng, O(n²) theo số ký tự; phân tích lại mẫu định dạng, O(n) với hằng số lớn; đóng gói số thành object, O(n), rất nhỏ.

Cột cuối để bạn tự kiểm chứng:

```bash
javac *.java
java -XX:StartFlightRecording=filename=before.jfr,settings=profile Measure
jfr view hot-methods before.jfr
jfr view allocation-by-class before.jfr
```

Ghi vào báo cáo cả chỗ bạn đoán sai. Đó là phần có ích nhất cho người đọc sau.

## Tự làm (You Do): hoàn thành dự án

1. Viết test so output với `SlowExporter`: danh sách rỗng, một hóa đơn, có trùng, 500 hóa đơn.
2. Sửa từng chỗ, mỗi chỗ một commit, mỗi commit một dòng trong bảng số đo.
3. Ghi JFR sau cùng. Phương thức nào đứng đầu? Có đáng làm tiếp không?
4. Viết báo cáo theo mẫu:

```
# Tối ưu xuất hóa đơn
Mục tiêu:      8000 hóa đơn < 10 ms
Môi trường:    CPU, JDK, lệnh chạy
Hiện trạng:    bảng n / 2n / 4n, nhận xét độ phức tạp
Nguyên nhân:   trích profile, phương thức nào, ai gọi
Thay đổi:      từng thay đổi, thời gian trước và sau
Kết quả:       bảng cuối, mức nhiễu
Hành vi:       output giữ nguyên, test nào chứng minh
Chưa làm:      điều còn nghi ngờ, việc để lại
```

Một lời giải để so **sau khi** bạn làm xong:

@@code FastExporter.java

Số đo cùng máy: 0,7 ms cho 8000 hóa đơn. Ba điểm đáng chú ý:

- `LinkedHashSet` vừa bỏ trùng vừa giữ thứ tự xuất hiện. `HashSet` sẽ làm đảo thứ tự dòng, và test bắt được ngay.
- `System.lineSeparator()` có mặt vì `%n` trong bản cũ phụ thuộc hệ điều hành. Đổi thành `\n` là đổi output trên Windows.
- `long` thay `Long`: gần như không ảnh hưởng thời gian, sửa vì đúng kiểu.

Tiêu chí tự chấm: người khác chạy lại được chỉ bằng báo cáo; mỗi thay đổi có số riêng; nói rõ mức nhiễu; có mục "Chưa làm".

# Lỗi hay gặp

## 1. Test chỉ so số dòng

Output thiếu dòng tổng hoặc sai thứ tự vẫn qua. Sửa: so cả chuỗi với bản gốc.

## 2. Gộp mọi thay đổi vào một lần đo

"Từ 87 ms xuống 0,7 ms" mà không biết phần nào do `StringBuilder`, phần nào do `Set`. Lần sau gặp vấn đề tương tự, bạn không học được gì. Sửa: một thay đổi, một dòng số.

## 3. Ngoại suy quá xa

Đo tới 8000 rồi hứa cho 10 triệu. Ở kích thước đó, bộ nhớ và GC mới là chuyện chính, vì cả file nằm trong một chuỗi. Sửa: nói rõ khoảng đã đo; với dữ liệu lớn thì ghi thẳng ra `Writer`.

## 4. Giấu thay đổi không có tác dụng

Bạn thử tái sử dụng `Formatter`, không nhanh hơn, rồi im lặng xóa đi. Người sau sẽ thử lại đúng thứ đó. Sửa: ghi một dòng "đã thử, không đáng kể".

# Tóm tắt

- Đo ở nhiều kích thước để thấy độ phức tạp.
- Đoán trước, profile sau, ghi lại chỗ đoán sai.
- Mỗi thay đổi có số trước và sau của riêng nó.
- Báo cáo tốt thì lặp lại được và nói rõ giới hạn.

Bài tiếp theo: `058-testing-strategy`, chọn mức test cho hệ thống lớn hơn một chương trình.
=====QUIZ
# Quiz: Báo cáo tối ưu

Trả lời mà không mở lại bài.

1. Đo được 10 ms, 40 ms, 160 ms ở n, 2n, 4n. Độ phức tạp là gì?
2. Vì sao từ 2000 lên 4000 thời gian chưa tăng gấp bốn dù thuật toán có phần O(n²)?
3. `csv += line` trong vòng lặp tốn bao nhiêu? Vì sao?
4. Vì sao bản nhanh dùng `LinkedHashSet` mà không dùng `HashSet`?
5. Đổi `%n` thành `\n` có phải là tối ưu vô hại không?
6. Kể các mục mà một báo cáo hiệu năng cần có để người khác lặp lại được.
7. Bạn thử một thay đổi và nó không giúp gì. Có ghi vào báo cáo không?
8. Số đo tới 8000 phần tử. Bạn viết gì về trường hợp 10 triệu?

<details><summary>Đáp án gợi ý</summary>

1. O(n²): gấp đôi dữ liệu thì thời gian gấp bốn.
2. Phần tuyến tính có hằng số lớn còn chiếm ưu thế khi n nhỏ.
3. O(n²) theo tổng số ký tự, vì mỗi lần tạo chuỗi mới và chép lại toàn bộ phần đã có.
4. Để giữ thứ tự xuất hiện của hóa đơn; `HashSet` không giữ thứ tự.
5. Không. `%n` theo hệ điều hành, nên output trên Windows sẽ đổi.
6. Mục tiêu, môi trường và lệnh chạy, dữ liệu, số trước và sau, mức nhiễu, bằng chứng profile, test, phần chưa làm.
7. Có, một dòng, để người sau không thử lại.
8. Chưa đo. Nói rõ khoảng đã đo và rủi ro về bộ nhớ, đề xuất ghi theo luồng.

</details>
