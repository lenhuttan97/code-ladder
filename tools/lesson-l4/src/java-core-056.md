title: "Case study: tìm điểm nóng và chứng minh cải thiện"
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/regex/Pattern.html
+ https://docs.oracle.com/en/java/javase/21/docs/specs/man/jfr.html

# Mục tiêu

Sau bài này, người học làm được:

1. Đi từ bản ghi JFR tới đúng dòng cần sửa.
2. Sửa từng chỗ một, mỗi lần đều có số trước và sau.
3. Giữ hành vi cũ bằng test so với bản gốc.
4. Trình bày kết quả để người khác tin và lặp lại được.

# Giải thích

Bài 055 giới thiệu công cụ. Bài này dùng chúng từ đầu tới cuối trên một chương trình đọc log: đếm số người dùng, và với mỗi trang đếm lượt cùng thời gian chậm nhất.

## Vòng lặp tối ưu

1. Đặt mục tiêu bằng số.
2. Viết test so với bản gốc.
3. Ghi JFR, tìm chỗ chiếm nhiều mẫu nhất.
4. Sửa **một** chỗ. Đo lại. Giữ hoặc bỏ.
5. Quay lại bước 3 cho tới khi đạt mục tiêu.

Mục tiêu ở đây: 20 000 dòng dưới 20 ms.

## Để đổi được, phải có ranh giới

Mọi phiên bản cài cùng interface `LogSummarizer`. Nhờ vậy test và phần đo nhận bất kỳ phiên bản nào, và chương trình gọi không biết bản nào đang chạy.

@@code LogSummarizer.java

@@code Summary.java

# Ví dụ

## Ví dụ mẫu (I Do): ba vòng

Kết quả mong muốn trên ba dòng log:

@@code Demo.java

@@out Demo.java

**Bản gốc**, đúng và chậm:

@@code SlowSummarizer.java

Người mới đọc sẽ chỉ vào ba dòng `replaceAll`. Hỏi JFR:

```bash
java -XX:StartFlightRecording=filename=slow.jfr,settings=profile RunLong slow
jfr view hot-methods slow.jfr
```

```
java.util.ArrayList.indexOfRange(Object, int, int)                       423  88.68%
java.util.TreeMap.put(Object, Object, boolean)                             8   1.68%
java.util.regex.Pattern.expr(Pattern$Node)                                 6   1.26%
```

89% nằm trong `ArrayList.contains`. Biểu thức chính quy chỉ là vài phần trăm. Sửa `replaceAll` trước thì gần như không ai nhận ra.

**Vòng 1**: đổi `List<String> users` thành `HashSet` (`SetSummarizer.java`). Ghi lại:

```
java.util.regex.Pattern$CharPropertyGreedy.match(Matcher, ...)            59  14.68%
java.util.HashMap.putVal(int, Object, Object, boolean, boolean)           41  10.20%
java.util.regex.Pattern.sequence(Pattern$Node)                            37   9.20%
java.util.regex.Matcher.reset()                                           34   8.46%
```

Bức tranh khác hẳn. Không còn một thủ phạm lớn, nhưng nhiều dòng cùng thuộc `java.util.regex`. Góc nhìn cấp phát xác nhận:

```
$ jfr view allocation-by-class set.jfr
int[]                                                                                        26.82%
java.util.regex.Pattern$CharProperty                                                         13.86%
```

`Pattern$CharProperty` là mảnh của một biểu thức đã biên dịch. Nó xuất hiện nhiều vì `String.replaceAll` biên dịch lại biểu thức ở **mỗi** lần gọi: 60 000 lần cho 20 000 dòng.

**Vòng 2**: định dạng cố định, phân cách bằng dấu cách, nên một lần `split` là đủ:

@@code SplitSummarizer.java

**Đo cả ba** (`Measure.java`, tốt nhất trong 10 vòng, JDK 21):

```
SlowSummarizer       114.0 ms    1.1x
SetSummarizer         19.1 ms    6.5x
SplitSummarizer        4.7 ms   26.1x
```

Vòng 1 đã vừa đạt mục tiêu 20 ms nhưng quá sát. Vòng 2 cho khoảng dư, và code ngắn hơn, nên đáng giữ.

Dòng đầu ghi `1.1x` thay vì `1.0x`: cùng một bản, đo hai lần, lệch 10%. Đó là mức nhiễu. Mọi cải thiện nhỏ hơn 10% trong bảng này đều không đáng tin.

## Test giữ kết quả

@@code SummarizerTest.java

Phần so hiệu năng dùng ngưỡng rất rộng (gấp 3, trong khi đo được gấp hơn 20). Ngưỡng sát sẽ làm test đỏ ngẫu nhiên trên máy CI đang bận.

## Cùng làm (We Do): đọc vòng tiếp theo

Hồ sơ của `SplitSummarizer`:

```
SplitSummarizer.summarize(List)                                           96  29.18%
java.util.HashMap.putVal(int, Object, Object, boolean, boolean)           63  19.15%
java.util.Arrays.checkLength(int, int)                                    59  17.93%
java.lang.String.split(char, int, boolean)                                40  12.16%
java.util.TreeMap.getEntry(Object)                                        24   7.29%
```

```
Bỏ hẳn TreeMap.getEntry thì nhanh thêm tối đa:    ____ %
Có nên làm vòng 3 không? Vì sao?                  ____
```

Đáp án: khoảng 7%; không. Mục tiêu đã đạt, chi phí đã rải đều, và phần lợi còn nhỏ hơn mức nhiễu.

## Tự làm (You Do)

1. Giữ biểu thức chính quy nhưng biên dịch một lần thành `static final Pattern`, dùng một `Matcher` với ba nhóm. Đo. So với `split` về tốc độ và về khả năng phát hiện dòng sai định dạng.
2. Đưa vào một dòng hỏng (`"t1 lan"`). Ba phiên bản phản ứng khác nhau thế nào? Phiên bản nào bạn muốn chạy trên production?
3. Lặp lại quy trình với 200 000 dòng. Tỷ lệ cải thiện của vòng 1 thay đổi ra sao, vì sao?

Gợi ý: bài 2, bản `replaceAll` không khớp thì trả lại cả dòng, rồi `parseInt` ném lỗi; bản `split` ném `ArrayIndexOutOfBoundsException`. Cả hai đều dừng cả lô, và thông báo đều khó hiểu. Bài 3: `contains` duyệt danh sách người dùng, và danh sách dài theo số dòng, nên tỷ lệ tăng.

# Lỗi hay gặp

## 1. Sửa chỗ quen mắt

Ở bản gốc, regex chiếm vài phần trăm. Dành buổi sáng tối ưu nó thì chương trình từ 114 ms còn khoảng 110. Sửa: mở profile trước khi mở IDE.

## 2. Giữ profile cũ cho vòng sau

Sau vòng 1, thứ tự đảo lộn hoàn toàn. Sửa: ghi lại sau mỗi thay đổi.

## 3. Báo cáo số đẹp nhất

"Nhanh hơn 26 lần!" với dữ liệu nào, máy nào, bao nhiêu vòng? Sửa: kèm lệnh chạy, JDK, kích thước dữ liệu, mức nhiễu.

## 4. Thêm `parallelStream` thay cho việc tìm nguyên nhân

16 nhân chia nhau `ArrayList.contains` vẫn là thuật toán O(n²), và `ArrayList` không an toàn giữa các thread. Sửa: thuật toán trước, song song sau.

# Tóm tắt

- Mục tiêu, test, profile, sửa một chỗ, đo, lặp lại.
- Tên phương thức của thư viện dẫn ngược về dòng code của mình.
- Đo cùng một bản hai lần để biết mức nhiễu.
- Dừng khi đạt mục tiêu.

Bài tiếp theo: `057-mini-project-performance-report`, tự làm trọn quy trình và viết báo cáo.
=====QUIZ
# Quiz: Case study tối ưu

Trả lời mà không mở lại bài.

1. Kể năm bước của vòng lặp tối ưu.
2. Bản gốc có ba `replaceAll` mỗi dòng và một `contains`. Vì sao sửa `contains` trước?
3. `String.replaceAll` trong vòng lặp có chi phí ẩn nào? Nêu hai cách sửa.
4. Đo cùng một phiên bản hai lần ra 114 ms và 104 ms. Con số này dùng để làm gì?
5. Vì sao test hiệu năng dùng ngưỡng rộng như "nhanh gấp 3" dù đo được gấp 24?
6. Sau vòng 2, phương thức nóng nhất chiếm 29%, các phần khác rải đều. Bạn làm gì?
7. Bản nhanh dùng `split` xử lý dòng hỏng khác bản cũ. Đây là chuyện hiệu năng hay chuyện khác? Cần làm gì?
8. Một đồng nghiệp đề nghị `parallelStream` ngay từ đầu. Phản biện bằng hai ý.

<details><summary>Đáp án gợi ý</summary>

1. Đặt mục tiêu, viết test so với bản gốc, profile, sửa một chỗ rồi đo, lặp lại tới khi đạt.
2. Profile cho thấy `contains` chiếm 89%.
3. Biên dịch lại biểu thức ở mỗi lần gọi. Dùng `static final Pattern`, hoặc `split`/`indexOf` khi định dạng cố định.
4. Mức nhiễu: cải thiện dưới khoảng 10% chưa đáng tin.
5. Máy CI bận làm số đo dao động; ngưỡng sát gây lỗi giả.
6. Kiểm tra mục tiêu. Đã đạt thì dừng.
7. Là thay đổi hành vi. Quyết định cách xử lý dòng hỏng, viết test, nêu trong mô tả thay đổi.
8. Thuật toán O(n²) vẫn còn; cấu trúc dữ liệu không an toàn giữa các thread. Song song nhiều nhất cũng chỉ chia theo số nhân.

</details>
