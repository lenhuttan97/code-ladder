---
format: tiktok
type: beginner
lesson: ../lesson.md
title: "Java trong 3 phút: sinh ra để giải bài toán gì?"
label: "JAVA #000"
size: 1080x1920
target_duration: "2,5–3 phút"
voice: "Hải Đăng, temperature 0.8"
---

# Kịch bản TikTok: Java #000

Bản tóm tắt cả bài, theo thứ tự của `lesson.md`: Java là gì → bài toán năm
1991 → cách Java giải → cái giá → vì sao hệ thống lớn chọn Java. Không có code
trên màn hình. Số đo lấy từ kết quả thật của `code/run.sh` (JDK 21, Linux).

Bố cục dọc: chữ và sơ đồ ở nửa trên, phụ đề ở khoảng giữa dưới, chừa vùng đáy
cho giao diện của TikTok. Người dẫn chỉ ở cảnh 1 và cảnh 7 (`wave`).

---

## Cảnh 1. Mồi (0:00–0:05)

**Lời đọc:**

Cùng một chương trình, cùng một kết quả, mà lần này nhanh hơn chín lần. Vì sao?

**Hình:** Hai thanh dọc thật lớn: "677 ms" (xám, cao) và "71 ms" (xanh,
thấp). Chữ: "Cùng code. Cùng kết quả." Người dẫn `wave` ló ra ở góc.

**Thời lượng:** khoảng 5 giây.

## Cảnh 2. Java là gì (0:05–0:35)

**Lời đọc:**

Câu trả lời nằm ở cách Java được thiết kế. Mình tóm tắt Java trong ba phút.

Java là một ngôn ngữ lập trình, đi kèm một máy ảo.

Java không dịch chương trình riêng cho từng loại máy. Nó dịch một lần, ra một ngôn ngữ chung, gọi là bytecode.

Mỗi máy có một phiên dịch viên, là máy ảo Java, gọi tắt là JVM. Nhờ vậy, cùng một file, chạy được trên Windows, macOS, hay Linux. Viết một lần, chạy mọi nơi.

**Hình:** Nhãn `JAVA #000`. Sơ đồ dọc: "Hello.java" → "bytecode" (xanh) → ba
khối "JVM" trên ba nhãn hệ điều hành. Chữ cuối: "Write once, run anywhere".

**Thời lượng:** khoảng 30 giây.

## Cảnh 3. Bài toán năm 1991 (0:35–1:00)

**Lời đọc:**

Vì sao lại làm vậy? Năm một nghìn chín trăm chín mươi mốt, một nhóm kỹ sư ở Sun Microsystems muốn viết phần mềm cho TV và hộp giải mã.

Họ gặp năm vấn đề. Thiết bị dùng đủ loại chip. Lỗi bộ nhớ làm máy treo. Code lạ tải qua mạng. Ngôn ngữ C plus plus quá phức tạp. Và thiết bị phải làm nhiều việc cùng lúc.

Rồi Internet bùng nổ, với đúng năm vấn đề đó.

**Hình:** "1991 · Green Project". Năm thẻ xếp dọc, hiện lần lượt, đánh số xám
1–5. Cuối cảnh: hình quả địa cầu nối tới năm thẻ.

**Thời lượng:** khoảng 25 giây.

## Cảnh 4. Java giải thế nào (1:00–1:55)

**Lời đọc:**

Java giải từng vấn đề một.

Nhiều loại chip, thì dùng bytecode và máy ảo.

Lỗi bộ nhớ, thì bỏ con trỏ, có bộ dọn rác tự dọn bộ nhớ, và kiểm tra mảng. Giống tủ đồ mười ngăn, đòi mở ngăn mười một, là bị báo lỗi ngay.

Code lạ, thì có bộ kiểm tra bytecode, giống cửa an ninh ở sân bay.

C plus plus phức tạp, thì giữ cú pháp quen thuộc, nhưng bỏ phần dễ gây lỗi.

Làm nhiều việc cùng lúc, thì có sẵn thread, tức là luồng. Giống nhiều đầu bếp cùng nấu trong một bếp.

Còn tốc độ, thì có JIT, tức là dịch đúng lúc. Đoạn code nào chạy nhiều, máy ảo dịch hẳn ra mã máy. Giống con đường ngày nào cũng đi, thì thuộc lòng, không cần bản đồ. Đó là lý do lúc nãy, sáu trăm bảy mươi bảy mili giây, còn bảy mươi mốt.

**Hình:** Bảng hai cột dọc, mỗi dòng hiện theo lời đọc: "Nhiều chip → bytecode
+ JVM"; "Lỗi bộ nhớ → không con trỏ, bộ dọn rác, kiểm tra mảng"; "Code lạ →
verifier"; "Phức tạp → cú pháp quen, bỏ phần nguy hiểm"; "Nhiều việc → thread";
"Tốc độ → JIT". Dòng JIT nối về hai thanh của cảnh 1. Chú thích nhỏ: "JDK 21,
Linux; con số thay đổi theo máy".

**Thời lượng:** khoảng 55 giây.

## Cảnh 5. Cái giá (1:55–2:20)

**Lời đọc:**

Nhưng không có gì miễn phí. Có máy ảo, thì khởi động chậm hơn. Có bộ dọn rác, thì tốn bộ nhớ hơn. Kiểu dữ liệu chặt, thì code dài hơn.

Đó không phải lỗi thiết kế. Đó là đánh đổi có chủ đích. Java chọn an toàn, ổn định, và chạy mọi nơi.

**Hình:** Ba dòng "Cơ chế → Cái giá": "JVM → khởi động chậm"; "Bộ dọn rác → tốn
RAM"; "Kiểu chặt → code dài". Chữ to cuối: "Đánh đổi có chủ đích".

**Thời lượng:** khoảng 25 giây.

## Cảnh 6. Vì sao ngân hàng chọn Java (2:20–2:45)

**Lời đọc:**

Và đó chính là thứ hệ thống lớn cần. Ngân hàng cần hệ thống chạy ổn định hàng chục năm, chịu tải lớn, và hàng trăm người cùng sửa code.

Java giữ được code cũ chạy trên bản mới. Càng chạy lâu càng nhanh. Và có hệ sinh thái khổng lồ. Ba mươi năm sau, Java vẫn ra bản mới mỗi sáu tháng.

**Hình:** Ba thẻ: "Ổn định nhiều năm", "Chịu tải lớn", "Nhiều người cùng sửa".
Dòng dưới: "1996 → 2026 · Java 27".

**Thời lượng:** khoảng 25 giây.

## Cảnh 7. Chốt (2:45–2:55)

**Lời đọc:**

Muốn hiểu sâu từng phần, xem bản đầy đủ trên YouTube nhé. Bài sau, mình cài JDK và viết chương trình Java đầu tiên.

**Hình:** Người dẫn `wave`. Chữ: "Bản đầy đủ: Java #000 trên YouTube". Thẻ bài
sau: "JAVA #001: Cài JDK và IDE".

**Thời lượng:** khoảng 10 giây.
