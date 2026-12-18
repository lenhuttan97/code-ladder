---
format: youtube
type: beginner
lesson: ../lesson.md
title: "Java sinh ra để giải bài toán gì? Vì sao ngân hàng vẫn tin dùng sau 30 năm"
label: "JAVA #000"
size: 1920x1080
target_duration: "12–14 phút"
voice: "Hải Đăng, temperature 0.8"
---

# Kịch bản YouTube: Java #000

Loại `beginner` (bài L0): mỗi khái niệm có một so sánh đời thường, thuật ngữ
tiếng Anh giải nghĩa ngay trong câu, không có code trên màn hình (tối đa một
dòng lệnh). Mọi chi tiết kỹ thuật lấy từ `lesson.md`.

Người dẫn chỉ xuất hiện ở cảnh 1 (`point`), cảnh 19 (`shrug`) và cảnh 20
(`wave`). Các cảnh khác chỉ có sơ đồ và chữ.

Thời lượng ước tính theo tốc độ đọc đo được trong `docs/video-workflow.md`
(375 ký tự cho 22.7 giây, khoảng 16.5 ký tự mỗi giây), cộng chỗ nghỉ.

---

## Cảnh 1. Mồi (0:00–0:20)

**Lời đọc:**

Năm một nghìn chín trăm chín mươi sáu, phiên bản đầu tiên của một ngôn ngữ lập trình ra mắt.

Ba mươi năm sau, khi các bạn chuyển tiền, xem phim, hay đặt hàng online, rất có thể nó vẫn đang chạy ở phía sau.

Nó tên là Java.

Vì sao một ngôn ngữ ba mươi tuổi, vẫn được các ngân hàng tin tưởng?

**Hình:** Người dẫn `point` bên trái. Bên phải hiện lần lượt: "1996", mũi tên
sang "2026", rồi ba biểu tượng đơn giản: ngân hàng, màn hình phim, giỏ hàng.
Chữ cuối cảnh: "Vì sao vẫn là Java?"

**Thời lượng:** khoảng 20 giây.

## Cảnh 2. Hứa (0:20–0:40)

**Lời đọc:**

Xin chào các bạn, mình là code ladder. Đây là bài số không, bài mở đầu của track Java.

Xem hết video này, các bạn sẽ hiểu Java sinh ra để giải bài toán gì, nó giải bằng cách nào, và vì sao các hệ thống lớn chọn nó.

Cả những điểm yếu của nó nữa, vì không có lựa chọn nào là miễn phí.

**Hình:** Nhãn `JAVA #000` màu xanh, tiêu đề "Java sinh ra để giải bài toán
gì?". Ba dòng hiện dần: "Bài toán", "Cách giải", "Cái giá".

**Thời lượng:** khoảng 20 giây.

## Cảnh 3. Java là gì: chuyện dịch một cuốn sách (0:40–1:40)

**Lời đọc:**

Trước hết, Java là gì?

Java là một ngôn ngữ lập trình, đi kèm một máy ảo để chạy chương trình viết bằng nó.

Nghe hơi khó hiểu, nên mình kể một câu chuyện.

Các bạn viết một cuốn sách bằng tiếng Việt. Các bạn muốn người Nhật, người Pháp, người Đức đều đọc được.

Cách thứ nhất, là dịch riêng cuốn sách sang từng thứ tiếng. Muốn thêm một nước, lại dịch thêm một lần.

Máy tính cũng vậy. Windows, macOS, Linux, chip Intel, chip ARM, mỗi loại máy giống như một thứ tiếng riêng. Các ngôn ngữ như C hay C plus plus, phải dịch chương trình riêng cho từng loại máy.

Java chọn cách thứ hai. Dịch cuốn sách một lần, sang một ngôn ngữ chung, gọi là bytecode.

Rồi ở mỗi nước, có sẵn một phiên dịch viên. Phiên dịch viên này đọc bytecode, và nói lại bằng tiếng của máy đó.

Phiên dịch viên đó tên là JVM, viết tắt của Java Virtual Machine, tức là máy ảo Java.

Dịch một lần, chạy ở mọi nơi. Đó là khẩu hiệu nổi tiếng nhất của Java: Write once, run anywhere.

**Hình:** Sơ đồ dựng dần, trái sang phải.

1. Một cuốn sách "Tiếng Việt".
2. Cách 1 (xám): ba mũi tên tách ra ba cuốn "Windows", "macOS", "Linux", mỗi
   mũi tên ghi "dịch lại".
3. Cách 2: một mũi tên tới một khối "bytecode" (tô xanh), từ đó ba mũi tên tới
   ba khối "JVM" nhỏ, mỗi khối nằm trên một nhãn hệ điều hành.
4. Chữ lớn cuối cảnh: "Write once, run anywhere".

**Thời lượng:** khoảng 60 giây.

## Cảnh 4. JVM, JRE, JDK (1:40–2:15)

**Lời đọc:**

Khi cài Java, các bạn sẽ gặp ba cái tên. JVM, JRE, và JDK.

JVM là phiên dịch viên, nó chạy bytecode.

JRE, tức Java Runtime Environment, là phiên dịch viên cộng thêm bộ từ điển, tức là thư viện có sẵn. Có JRE là đủ để chạy chương trình.

Còn JDK, tức Java Development Kit, là cả một xưởng in sách. Nó có JRE, và có thêm công cụ để viết và dịch code.

Người học lập trình như chúng ta, thì cần cài JDK.

**Hình:** Ba hình chữ nhật lồng nhau: trong cùng "JVM" (phiên dịch viên),
giữa "JRE" (+ từ điển), ngoài cùng "JDK" (+ xưởng in). Khối "JDK" tô xanh ở
câu cuối.

**Thời lượng:** khoảng 35 giây.

## Cảnh 5. Năm 1991: bài toán ban đầu (2:15–3:30)

**Lời đọc:**

Giờ đến câu hỏi quan trọng nhất. Muốn hiểu một ngôn ngữ, hãy hỏi: nó sinh ra để giải bài toán nào?

Năm một nghìn chín trăm chín mươi mốt, ở công ty Sun Microsystems, một nhóm kỹ sư do James Gosling dẫn đầu bắt đầu một dự án tên là Green Project.

Mục tiêu không phải là web. Mục tiêu là viết phần mềm cho thiết bị điện tử trong nhà, như TV, hay hộp giải mã truyền hình.

Họ dùng C plus plus, và gặp năm vấn đề.

Một, thiết bị dùng đủ loại chip. Đổi chip là phải dịch lại, thậm chí sửa lại code.

Hai, lỗi bộ nhớ. Trong C plus plus, chỉ cần một con trỏ trỏ sai chỗ, là chương trình hỏng. Máy tính treo thì khởi động lại được. Còn TV của khách treo, thì đó là sản phẩm lỗi.

Ba, thiết bị nối mạng sẽ nhận code từ nơi khác. Code đó có thể có lỗi, hoặc cố tình phá hoại.

Bốn, C plus plus quá phức tạp. Có quá nhiều cách để tự bắn vào chân mình.

Và năm, thiết bị phải làm nhiều việc cùng lúc. Vừa nhận tín hiệu, vừa vẽ giao diện, vừa chờ người dùng bấm nút.

**Hình:** Dòng chữ "1991 · Sun Microsystems · Green Project". Hình TV và hộp
giải mã vẽ nét đơn giản. Năm thẻ hiện lần lượt theo lời đọc, đánh số xám 1–5:
"Nhiều loại chip", "Lỗi bộ nhớ", "Code lạ từ mạng", "C++ quá phức tạp",
"Nhiều việc cùng lúc". Thẻ đang nói tới tô xanh.

**Thời lượng:** khoảng 75 giây.

## Cảnh 6. Internet đến đúng lúc (3:30–4:05)

**Lời đọc:**

Thị trường TV thông minh lúc đó chưa sẵn sàng. Dự án suýt thất bại.

Nhưng rồi Internet bùng nổ. Và Internet có đúng năm vấn đề đó.

Hàng triệu máy tính khác loại nhau. Code tải về từ những trang web lạ. Cần chạy ở mọi nơi, và cần an toàn.

Bài toán của chiếc TV, hoá ra lại là bài toán của cả thế giới mạng. Java đến đúng lúc.

**Hình:** Năm thẻ của cảnh 5 thu nhỏ, xếp thành cột bên trái. Bên phải hiện
hình quả địa cầu đơn giản nối tới nhiều máy tính khác nhau. Năm đường nối từ
năm thẻ sang quả địa cầu.

**Thời lượng:** khoảng 35 giây.

## Cảnh 7. Vấn đề 1: nhiều loại chip, giải bằng bytecode (4:05–4:45)

**Lời đọc:**

Giờ xem Java giải từng vấn đề thế nào.

Vấn đề một, nhiều loại chip. Triết lý của Java là: trung lập với phần cứng, chạy ở mọi nơi.

Cách làm thì các bạn đã thấy. Dịch ra bytecode, rồi mỗi nền tảng có một JVM riêng.

Nhưng còn một chi tiết nhỏ mà rất hay. Trong C, một số nguyên có thể dài ngắn khác nhau tuỳ máy. Còn trong Java, kiểu số nguyên, gọi là int, luôn dài ba mươi hai bit, ở mọi máy.

Giống như một mét, ở đâu cũng là một mét. Không có chuyện mét ở Hà Nội dài hơn mét ở Paris.

**Hình:** Tiêu đề "1. Nhiều loại chip → chạy mọi nơi". Sơ đồ thu nhỏ của
cảnh 3. Sau đó hai cây thước cạnh nhau: "C: int = tuỳ máy" (xám), "Java: int =
32 bit ở mọi máy" (xanh).

**Thời lượng:** khoảng 40 giây.

## Cảnh 8. Vấn đề 2: lỗi bộ nhớ, giải bằng bốn lớp bảo vệ (4:45–6:00)

**Lời đọc:**

Vấn đề hai, lỗi bộ nhớ. Triết lý của Java là: vững chắc. Chương trình không được dễ dàng tự làm hỏng mình.

Java dùng bốn cách.

Cách thứ nhất, bỏ phép toán con trỏ. Con trỏ trong C giống như một chiếc chìa khoá vạn năng, mở được mọi phòng trong khách sạn, kể cả phòng không phải của mình. Java chỉ đưa cho các bạn chìa khoá đúng phòng.

Cách thứ hai, garbage collector, tức là bộ dọn rác. Trong C, dùng xong bộ nhớ phải tự trả lại. Quên trả, là rò rỉ. Trả hai lần, là hỏng. Trong Java, có người tự đi dọn, giống nhân viên quán ăn dọn bàn khi khách đã về.

Cách thứ ba, kiểm tra chỉ số mảng. Mảng giống một dãy tủ đồ có mười ngăn. Các bạn đòi mở ngăn thứ mười một, Java báo lỗi ngay, chứ không lặng lẽ mở nhầm tủ của người khác.

Cách thứ tư, kiểu dữ liệu tĩnh. Giống một tờ đơn có ô chỉ được điền số. Điền chữ vào ô số, là bị trả lại ngay khi nộp, chứ không đợi đến lúc xử lý mới phát hiện.

**Hình:** Tiêu đề "2. Lỗi bộ nhớ → vững chắc". Bốn ô hiện lần lượt, mỗi ô một
hình nét đơn giản: chìa khoá vạn năng gạch chéo và chìa khoá một phòng; người
dọn bàn; dãy tủ 10 ngăn, ngăn 11 có dấu chấm than; tờ đơn có ô "số". Ô đang
nói tới tô xanh.

**Thời lượng:** khoảng 75 giây.

## Cảnh 9. Vấn đề 3: code lạ, giải bằng kiểm tra ở cổng (6:00–6:40)

**Lời đọc:**

Vấn đề ba, code lạ từ mạng. Triết lý: an toàn.

Trước khi chạy, bytecode phải đi qua bytecode verifier, tức là bộ kiểm tra bytecode. Giống cửa an ninh ở sân bay. Hành lý nào không đúng quy định, là không được lên máy bay.

Ngoài ra, phần nạp code, gọi là class loader, không cho code lạ giả danh những thành phần lõi của Java. Giống như không ai được tự in thẻ nhân viên để vào khu vực nội bộ.

**Hình:** Tiêu đề "3. Code lạ → an toàn". Một gói "bytecode" đi trên băng
chuyền qua cổng "verifier"; gói hợp lệ đi tiếp (xanh), gói hỏng dừng lại
(xám, có dấu ×). Sau đó thẻ "java.lang.String" thật cạnh thẻ giả bị chặn.

**Thời lượng:** khoảng 40 giây.

## Cảnh 10. Vấn đề 4 và 5: đơn giản, và làm nhiều việc cùng lúc (6:40–7:30)

**Lời đọc:**

Vấn đề bốn, C plus plus quá phức tạp. Triết lý: đơn giản, và quen thuộc.

Java giữ cú pháp giống C và C plus plus, để lập trình viên thời đó chuyển sang dễ dàng. Nhưng bỏ đi những phần dễ gây lỗi. Giống như một chiếc xe mới, vẫn vô lăng, vẫn chân ga quen thuộc, nhưng bỏ bớt những nút dễ bấm nhầm.

Vấn đề năm, làm nhiều việc cùng lúc. Triết lý: đa luồng. Mỗi luồng, hay thread, giống một đầu bếp trong bếp. Java có sẵn công cụ để nhiều đầu bếp cùng nấu, mà không giành nhau một cái chảo.

Từ Java hai mươi mốt, còn có virtual thread, tức luồng ảo. Rất nhẹ, nên một máy chủ có thể chạy hàng triệu tác vụ cùng lúc.

**Hình:** Hai nửa màn hình. Trái: "4. Phức tạp → đơn giản", hình vô lăng và
bảng điều khiển ít nút. Phải: "5. Nhiều việc → đa luồng", hình căn bếp với ba
đầu bếp, mỗi người một chảo; sau đó rất nhiều chấm nhỏ hiện ra với nhãn
"virtual thread (Java 21)".

**Thời lượng:** khoảng 50 giây.

## Cảnh 11. Còn tốc độ thì sao? JIT (7:30–8:30)

**Lời đọc:**

Đến đây, chắc các bạn sẽ hỏi. Có phiên dịch viên ở giữa, vậy Java có chậm không?

Ban đầu, đúng là chậm. Phiên dịch viên đọc từng câu, dịch từng câu.

Nên Java thêm một thứ gọi là JIT, viết tắt của Just In Time, tức là dịch đúng lúc.

Giống như lần đầu đi một con đường mới, các bạn vừa đi vừa nhìn bản đồ. Nhưng con đường nào ngày nào cũng đi, các bạn sẽ thuộc lòng, đi không cần bản đồ nữa.

JVM cũng vậy. Nó đếm xem đoạn code nào chạy nhiều, rồi dịch hẳn đoạn đó ra mã máy thật.

Mình đã thử trên máy của mình. Cùng một chương trình, cùng một kết quả. Chỉ dùng phiên dịch viên, mất khoảng sáu trăm bảy mươi mili giây. Bật JIT lên, chỉ còn khoảng bảy mươi mili giây. Nhanh hơn khoảng chín lần.

Vì thế, chương trình Java càng chạy lâu, càng nhanh. Rất hợp với máy chủ chạy liên tục hàng tháng trời.

**Hình:** Hình người đi đường cầm bản đồ, rồi cùng con đường không cầm bản đồ.
Sau đó biểu đồ hai thanh ngang, số thật từ `code/run.sh`: "Chỉ thông dịch
(-Xint): 677 ms" (xám, dài) và "Có JIT: 71 ms" (xanh, ngắn). Chú thích nhỏ:
"JDK 21, Linux; con số thay đổi theo máy".

**Thời lượng:** khoảng 60 giây.

## Cảnh 12. Triết lý thứ sáu: không làm vỡ code cũ (8:30–9:00)

**Lời đọc:**

Còn một triết lý nữa, không được viết trong tài liệu năm chín mươi sáu, nhưng quyết định số phận của Java. Đó là tương thích ngược.

Code viết cho Java cũ, phần lớn vẫn chạy được trên Java mới. Java chấp nhận đi chậm, để không làm vỡ code của người dùng.

Với một ngân hàng có hệ thống sống hai mươi năm, đây là điều quý nhất.

**Hình:** Một file `.class` cũ (nhãn "viết năm 2010") đi vào một khối JVM mới
(nhãn "Java 25") và vẫn có dấu tích xanh.

**Thời lượng:** khoảng 30 giây.

## Cảnh 13. Cái giá của triết lý (9:00–9:50)

**Lời đọc:**

Nhưng không có lựa chọn nào là miễn phí. Mỗi cách giải ở trên, đều có cái giá của nó.

Có máy ảo ở giữa, thì phải khởi động máy ảo trước. Nên Java khởi động chậm hơn những ngôn ngữ dịch thẳng ra mã máy.

Có người dọn rác, thì người đó cũng cần chỗ đứng. Java tốn nhiều bộ nhớ hơn.

Kiểu dữ liệu chặt, thì code dài hơn Python hay JavaScript.

Không có con trỏ, chạy trong máy ảo, thì không hợp để viết những thứ sát phần cứng, như driver hay nhân hệ điều hành.

Vậy nên, nhược điểm của Java không phải là lỗi thiết kế. Đó là đánh đổi có chủ đích. Java chọn an toàn, ổn định, chạy mọi nơi, và trả giá bằng tốc độ khởi động, bộ nhớ, và sự ngắn gọn.

**Hình:** Bảng hai cột, dòng hiện dần: "Cơ chế" và "Cái giá". JVM → khởi động
chậm; Bộ dọn rác → tốn RAM; Kiểu chặt → code dài; Không con trỏ → không hợp
lập trình cấp thấp. Câu chốt chữ to: "Đánh đổi có chủ đích".

**Thời lượng:** khoảng 50 giây.

## Cảnh 14. Hành trình của một chương trình Java (9:50–10:50)

**Lời đọc:**

Giờ mình ghép mọi thứ lại, xem một chương trình Java đi từ đầu đến cuối như thế nào.

Bước một, các bạn viết code vào một file, ví dụ Hello chấm java.

Bước hai, lệnh javac dịch file đó. Nếu có lỗi, nó dừng ngay.

Nếu không có lỗi, nó tạo ra một file mới. Tên là Hello chấm class. Trong file đó, là bytecode.

Một chi tiết vui. Mọi file class, đều bắt đầu bằng bốn byte giống nhau. Đọc lên thành hai chữ, cafe babe.

Bước ba, lệnh java khởi động JVM. JVM nạp file class vào, kiểm tra qua cửa an ninh verifier, rồi bắt đầu chạy. Lúc đầu là phiên dịch viên đọc từng câu. Đoạn nào chạy nhiều, thì JIT dịch ra mã máy.

Trong lúc chạy, các đối tượng được đặt trong một nhà kho chung, gọi là heap. Mỗi luồng có một bàn làm việc riêng, gọi là stack. Và người dọn rác, đi dọn trong nhà kho.

**Hình:** Sơ đồ dựng dần, trái sang phải, đánh số xám:
1. "Hello.java"
2. mũi tên "javac" → "Hello.class", bên dưới hiện 4 ô hex `CA FE BA BE`
3. mũi tên "java" → khối lớn "JVM" chứa ba khối nhỏ theo thứ tự: "nạp",
   "kiểm tra", "chạy: thông dịch + JIT"
4. bên dưới JVM: "heap (nhà kho chung)" và vài "stack (bàn riêng)"; hình người
   dọn rác đi trong heap.

Không hiện dòng lệnh: nhãn "javac" và "java" trên mũi tên là đủ.

**Thời lượng:** khoảng 60 giây.

## Cảnh 15. Ba mươi năm của Java (10:50–11:50)

**Lời đọc:**

Nhìn lại hành trình ba mươi năm.

Năm chín mươi mốt, Green Project bắt đầu. Ngôn ngữ ban đầu tên là Oak, tức cây sồi. Sau đó đổi thành Java, tên một loại cà phê, vì trùng nhãn hiệu.

Ngày hai mươi ba tháng một năm chín mươi sáu, JDK một chấm không ra mắt.

Những chương trình Java nhỏ chạy trong trình duyệt, gọi là applet, dần biến mất. Nhưng Java tìm được ngôi nhà thật sự của mình: máy chủ của các doanh nghiệp.

Năm hai nghìn không trăm linh sáu, Sun mở mã nguồn Java, thành dự án OpenJDK.

Năm hai nghìn không trăm mười, Oracle mua lại Sun, và quản lý Java từ đó.

Từ năm hai nghìn không trăm mười tám, Java ra phiên bản mới đều đặn sáu tháng một lần. Một số bản được hỗ trợ dài hạn, gọi là LTS, viết tắt của Long Term Support. Đó là Java tám, mười một, mười bảy, hai mươi mốt, và hai mươi lăm.

Bản mới nhất lúc mình làm video này, là Java hai mươi bảy, ra tháng chín năm hai nghìn không trăm hai mươi sáu.

**Hình:** Đường thời gian ngang, các mốc hiện theo lời đọc: 1991 Green
Project (Oak) · 1996 JDK 1.0 · 2006 OpenJDK · 2010 Oracle · 2018 nhịp 6 tháng
· LTS 8, 11, 17, 21, 25 (đánh dấu xanh) · 2026 Java 27.

**Thời lượng:** khoảng 60 giây.

## Cảnh 16. Vì sao hệ thống lớn chọn Java (11:50–12:25)

**Lời đọc:**

Vậy vì sao ngân hàng, bảo hiểm, thương mại điện tử, lại tin dùng Java?

Vì họ cần ba thứ. Chạy ổn định nhiều năm. Chịu được lượng người dùng rất lớn. Và hàng trăm người cùng sửa code mà không vỡ.

Và đó gần như chính là triết lý của Java. Tương thích ngược và LTS, cho sự ổn định. Kiểu chặt và bộ dọn rác, cho ít lỗi nghiêm trọng. JIT và đa luồng, cho chịu tải lớn.

Cộng thêm hệ sinh thái khổng lồ như Spring Boot, và rất nhiều người biết Java, nên dễ tuyển người, dễ bàn giao.

**Hình:** Ba cột "Ổn định nhiều năm", "Chịu tải lớn", "Nhiều người cùng sửa".
Dưới mỗi cột hiện các thẻ cơ chế tương ứng: "tương thích ngược, LTS"; "JIT, đa
luồng"; "kiểu chặt, hệ sinh thái, dễ tuyển người".

**Thời lượng:** khoảng 35 giây.

## Cảnh 17. Trong thực tế (12:25–12:55)

**Lời đọc:**

Một ví dụ trong thực tế. Netflix, dịch vụ xem phim mà nhiều bạn đang dùng, dùng Java cho hệ thống phía sau. Năm hai nghìn không trăm hai mươi ba, kỹ sư của Netflix đã lên sân khấu hội nghị QCon, để kể họ dùng Java như thế nào.

Và trên điện thoại, ứng dụng Android có thể viết bằng Java, bên cạnh Kotlin và C plus plus.

**Hình:** Hai thẻ: "Netflix: backend dùng Java" với nguồn nhỏ ở góc
"InfoQ, QCon SF 2023"; "Android: app viết được bằng Kotlin, Java, C++" với nguồn nhỏ
"developer.android.com". Không dùng logo của hai công ty, chỉ chữ.

**Thời lượng:** khoảng 30 giây.

## Cảnh 18. Ưu và nhược, khi nào chọn Java (12:55–13:35)

**Lời đọc:**

Tóm lại ưu và nhược.

Nên chọn Java khi làm backend cho doanh nghiệp, hệ thống giao dịch, xử lý dữ liệu lớn, hay dự án nhiều người, sống lâu năm.

Nên cân nhắc ngôn ngữ khác khi viết script nhỏ, phân tích dữ liệu nhanh, thì có Python. Làm giao diện web, thì có JavaScript. Cần công cụ khởi động tức thì, hoặc lập trình sát phần cứng, thì có Go, Rust, hay C.

Và tin vui là, Java vẫn đang trả bớt cái giá của mình. Code ngắn hơn, khởi động nhanh hơn, nhẹ hơn, qua từng phiên bản.

**Hình:** Hai cột: "Chọn Java khi…" (xanh) và "Cân nhắc thứ khác khi…" (xám),
các dòng hiện theo lời đọc.

**Thời lượng:** khoảng 40 giây.

## Cảnh 19. Lỗi hay gặp (13:35–14:15)

**Lời đọc:**

Trước khi kết thúc, có bốn hiểu lầm mà người mới hay gặp.

Một, Java và JavaScript là một. Không phải. Hai ngôn ngữ khác hẳn nhau, chỉ giống tên. Giống như car là xe hơi, còn carpet là tấm thảm.

Hai, Java chậm. Chỉ đúng lúc khởi động. Chạy lâu rồi, nhờ JIT, Java rất nhanh.

Ba, Java đã chết. Java vẫn ra bản mới mỗi sáu tháng.

Bốn, cài JRE rồi mà không dịch được code. Vì muốn viết code, các bạn cần JDK.

**Hình:** Người dẫn `shrug` ở góc trái. Bốn thẻ hiện lần lượt, mỗi thẻ có câu
hiểu lầm gạch ngang (xám) và câu đúng (xanh) bên dưới.

**Thời lượng:** khoảng 40 giây.

## Cảnh 20. Chốt (14:15–14:45)

**Lời đọc:**

Vậy là các bạn đã biết. Java sinh ra để giải bài toán: nhiều loại máy, lỗi bộ nhớ, code lạ, và làm nhiều việc cùng lúc. Nó giải bằng bytecode, máy ảo, bộ dọn rác, và JIT. Còn những điểm yếu của nó, là cái giá có chủ đích.

Bài tiếp theo, mình sẽ cùng các bạn cài JDK, và tạo project Java đầu tiên.

Hẹn gặp lại các bạn.

**Hình:** Người dẫn `wave`. Một dòng tóm tắt: "Bài toán → Triết lý → Cơ chế →
Cái giá". Thẻ bài sau: "JAVA #001: Cài JDK và IDE".

**Thời lượng:** khoảng 30 giây.

---

## Kiểm tra phần bắt buộc (`beginner`)

- So sánh đời thường cho mỗi khái niệm: dịch sách (bytecode, JVM), từ điển và
  xưởng in (JRE, JDK), thước một mét (`int` 32 bit), chìa khoá (con trỏ),
  người dọn bàn (GC), tủ đồ (kiểm tra mảng), tờ đơn (kiểu tĩnh), cửa an ninh
  (verifier), thẻ nhân viên (class loader), xe ít nút (đơn giản), đầu bếp
  (thread), đường quen (JIT), nhà kho và bàn làm việc (heap, stack).
- Thuật ngữ tiếng Anh giải nghĩa ngay: bytecode, JVM, JRE, JDK, garbage
  collector, verifier, class loader, thread, virtual thread, JIT, applet, LTS,
  heap, stack.
- Cảnh "trong thực tế" có nguồn: cảnh 17.
- Code trên màn hình: không có; số đo ở cảnh 11 lấy từ kết quả thật của
  `code/run.sh`.

## Nguồn dùng trong video

- Triết lý, mục tiêu thiết kế: https://www.oracle.com/java/technologies/language-environment.html
- Lịch sử 1991–1996: https://www.baeldung.com/java-history
- OpenJDK 2006: https://www.infoq.com/news/2006/11/open-source-java
- Oracle mua Sun 2010: https://www.sec.gov/Archives/edgar/data/1341439/000119312510015241/dex991.htm
- Nhịp 6 tháng: https://openjdk.org/jeps/322
- LTS: https://www.oracle.com/java/technologies/java-se-support-roadmap.html
- Java 27: https://www.oracle.com/news/announcement/oracle-releases-java-27-and-strengthens-post-quantum-cryptography-support-2026-09-15/
- Netflix: https://www.infoq.com/news/2023/10/java-at-netflix-bakker/ (QCon SF 2023: https://qconsf.com/presentation/oct2023/how-netflix-really-uses-java)
- Android: https://developer.android.com/guide/components/fundamentals

## Ghi chú cho bước 2 (TTS)

Thử VieNeu-TTS (Hải Đăng, 0.8) với các thuật ngữ của kịch bản, rồi phiên âm
lại bằng whisper `small`, tiếng Việt (2026-12-14). Phiên âm chỉ là dấu hiệu;
phải nghe lại bằng tai trước khi sửa.

- Chắc chắn có lỗi: câu dài nối nhiều "file X chấm Y" làm model lặp lại và bỏ
  mất nửa sau câu. Kịch bản đã tách cảnh 14 thành câu ngắn.
- Chắc chắn có lỗi: `CAFEBABE` viết hoa liền bị đọc lẫn ký tự. Kịch bản đã
  viết "cafe babe".
- Nghi đọc sai, nghe lại: `JRE` (nghe thành "JGE"), `javac` ("dư vắc"),
  `bytecode` ("bay cột"), `byte`, "C plus plus" ("HC++"), "file class".
  Nếu sai thật thì viết lại trong `video/assets/voice-youtube.txt`, ví dụ
  "J R E", "java c", "bai cốt", "xi plus plus"; không sửa trong kịch bản.
- Đọc đúng: JVM, JDK, JIT, garbage collector, class loader, virtual thread,
  "Write once, run anywhere".
