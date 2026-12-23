# Spec: video L0 java/core

Date: 2026-12-23 · Status: approved (uỷ quyền) · Khung chung: `2026-12-23-l0-videos-design.md` · Plan: `docs/plans/2026-12-23-l0-videos-java-plan.md`

## Người xem và mục tiêu

Người mới, có thể đã xem playlist Python. Sau 11 video họ hiểu Java chạy thế nào
và vì sao Java bắt khai báo kiểu, rồi mở `lesson.md` để gõ code.

## Hình xuyên suốt

Biến là **hộp có nhãn kiểu**: hộp `int` không bỏ vừa số có dấu chấm. Khác Python
(nhãn dán lên món đồ), vì đây là chỗ người học hai ngôn ngữ hay nhầm. JVM là người
phiên dịch đứng giữa chương trình và máy.

## Từng bài

| Bài | Video ngắn giải quyết | Cú lật | Khối của video dài | Hình đời thường |
|---|---|---|---|---|
| 000 Java là gì | Vì sao viết một lần chạy mọi máy? | Java không liên quan JavaScript | ngôn ngữ và JVM; bài toán và triết lý; đường đi của file; cái giá phải trả | bản nhạc và nhạc công |
| 001 JDK và IDE | JDK, JRE, JVM khác gì? | cài JRE thì không viết code được | ba lớp; chọn bản LTS; kiểm tra; nhiều JDK; IDE | bếp, đầu bếp và nhà hàng |
| 002 Chương trình đầu tiên | `javac` rồi `java`: vì sao hai bước? | tên file phải khớp tên lớp | `.java` và `.class`; `main`; `print` và `println` | dịch sách rồi mới đọc |
| 003 Biến và kiểu | Vì sao 59 chia 60 ra 0? | "123" không phải số 123 | hộp có kiểu; `String`; `final`; chia số nguyên | hộp đúng cỡ |
| 004 Hoá đơn | Vì sao tính tiền ra sai? | thứ tự phép toán | chia bài toán; hằng số; thứ tự; tên biến | tờ hoá đơn |
| 005 Toán tử | `=` và `==` | `1 < x < 10` không chạy trong Java | số học; gán; so sánh; logic; thứ tự | cân hai đĩa |
| 006 Chuỗi | Hai chuỗi giống hệt mà `==` nói khác | `substring` không sửa chuỗi gốc | nối; cắt; `equals`; định dạng | hai tờ giấy cùng nội dung |
| 007 Rẽ nhánh | Quên `break` thì chuyện gì xảy ra? | rơi xuống nhánh dưới | `if/else`; nhiều nhánh; `switch` | cầu trượt nhiều tầng |
| 008 Vòng lặp | `for`, `while`, `do-while`: chọn cái nào? | quên tăng biến đếm | bốn kiểu lặp; `break`, `continue` | chạy vòng quanh sân |
| 009 Mảng | Mảng 5 phần tử, vì sao không có số 5? | `Arrays.sort` sửa ngay mảng cũ | khai báo; chỉ số; duyệt; sắp xếp, sao chép | dãy tủ đánh số từ 0 |
| 010 Máy tính console | Một dòng "3 + 4" máy hiểu thế nào? | chia cho 0 | đọc; tách; chọn phép; lặp và thoát | quầy tiếp nhận từng bước |

## Lưu ý riêng

- Bài 000 có kịch bản cũ đã dừng ngày 2026-12-17. Giữ nguyên hai file `.md` cũ,
  làm kịch bản mới từ `lesson.md` trong file mới.
- Kiểm lại bản LTS và bản mới nhất ở trang chính thức trước khi viết 000 và 001.
- Chín bài có chủ đề trùng Python: dùng hình khác và nói một câu "khác Python ở
  chỗ…" khi có, để người xem cả hai playlist không thấy lặp.
