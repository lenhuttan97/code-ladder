title: "Kiến trúc JVM: từ file .class tới mã máy"
+ https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html  # runtime data areas
+ https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html  # loading, linking, initializing

# Mục tiêu

Sau bài này, người học làm được:

1. Kể ba phần của JVM: nạp class, vùng nhớ, bộ thực thi.
2. Dự đoán khi nào khối `static` của một class chạy.
3. Phân biệt stack và heap, và giải thích việc truyền tham số.
4. Đọc bytecode của một phương thức ngắn bằng `javap`.

# Giải thích

Bài 002 dịch `Hello.java` thành `Hello.class` rồi chạy bằng lệnh `java`. Máy của bạn không hiểu file `.class`. Vậy cái gì chạy nó?

## Ba phần

1. **Class loader** tìm và nạp class khi cần tới, không nạp hết từ đầu.
2. **Vùng nhớ**: heap chứa object, dùng chung cho mọi thread. Mỗi thread có một stack riêng; mỗi lần gọi phương thức đặt lên đó một **frame** gồm biến cục bộ và ngăn tính toán. Thông tin về class nằm ở metaspace, ngoài heap.
3. **Bộ thực thi**: lúc đầu thông dịch từng lệnh bytecode, sau đó biên dịch phương thức chạy nhiều thành mã máy (JIT).

## Nạp khác với khởi tạo

**Nạp** là đọc file `.class`. **Khởi tạo** là chạy khối `static` và gán các trường `static`. Khởi tạo xảy ra đúng một lần, ở lần **dùng thật** đầu tiên: tạo object, gọi phương thức static, đọc trường static không phải hằng số.

# Ví dụ

## Ví dụ mẫu (I Do): class được khởi tạo lúc nào?

@@code ClassLoading.java

@@out ClassLoading.java

1. `NAME` là hằng số biết trước lúc biên dịch. `javac` chép thẳng chuỗi `"shop"` vào nơi dùng, nên `Settings` chưa được khởi tạo.
2. Khai báo biến `Settings settings` cũng chưa cần tới class.
3. Đọc `LOCK` mới là lần dùng thật đầu tiên. Khối `static` chạy, và chỉ chạy một lần.
4. Ba dòng cuối là chuỗi class loader: `bootstrap` (hiện ra là `null`) nạp `String`, `platform` ở giữa, `app` nạp code của bạn. Loader con hỏi loader cha trước, nên bạn không thể thay `java.lang.String` bằng bản của mình.

## Stack và heap

@@code StackAndHeap.java

@@out StackAndHeap.java

`change` nhận **bản sao** của hai giá trị: số 2, và tham chiếu tới giỏ. Gán `count = 99` đổi bản sao trong frame của `change`. `cart.items = 99` đi theo tham chiếu tới object trên heap, nơi `main` cũng đang nhìn. Gán `cart = new Cart()` lại chỉ đổi bản sao. Java luôn truyền theo giá trị; giá trị đó có thể là một tham chiếu.

## Đọc bytecode

`total` tính `price * count + 5`. Chạy `javac Total.java && javap -c Total`:

```
  static int total(int, int);
    Code:
       0: iload_0
       1: iload_1
       2: imul
       3: iconst_5
       4: iadd
       5: ireturn
```

Mỗi lệnh lấy số từ ngăn tính toán rồi đặt kết quả lại: đẩy hai tham số, nhân, đẩy 5, cộng, trả về. Chữ `i` nghĩa là `int`. Bytecode này giống nhau trên Windows, Linux và macOS; phần khác nhau nằm trong JVM.

## JIT: càng chạy càng nhanh

`WarmUp.java` gọi cùng phương thức 200 lần. Một lần chạy cho:

```
round 1: 46 microseconds
round 10: 43 microseconds
round 200: 2 microseconds
```

Cùng một phép tính, nhanh hơn khoảng 20 lần sau khi JIT biên dịch. Vì vậy đo một lần rồi kết luận là sai; bài 055 quay lại chuyện này.

## Cùng làm (We Do): lỗi khởi tạo báo tên lạ

@@code BrokenInitializer.java

Dự đoán hai dòng: lần đầu đọc `PORT` lỗi gì? Lần thứ hai thì sao, có thử đọc lại `"eighty"` không?

@@out BrokenInitializer.java

Khởi tạo chỉ được thử **một lần**. Lần đầu lỗi thật nằm trong `ExceptionInInitializerError`. Từ lần sau, class bị coi là hỏng và bạn thấy `NoClassDefFoundError: Could not initialize class`. Gặp thông báo này trong log, hãy tìm ngược lên lần lỗi **đầu tiên**; ở đây dòng `Caused by` cũng nhắc lại nó.

## Tự làm (You Do)

1. Thêm `static { System.out.println("..."); }` vào hai class cha con. Tạo object của class con. Khối nào chạy trước?
2. Viết phương thức có vòng `for`, đọc bytecode của nó. Lệnh nào quay ngược lên đầu vòng lặp?
3. Chạy `java -Xlog:class+load ClassLoading.java | wc -l`. Có bao nhiêu class được nạp cho một chương trình nhỏ?

Lời giải: (1) cha trước, con sau; (2) `goto` ở cuối vòng, còn `if_icmpge` để thoát; (3) vài trăm tới hơn một nghìn, tùy phiên bản và cách chạy.

# Lỗi hay gặp

## 1. Đệ quy không có điểm dừng

@@code BrokenRecursion.java

@@out BrokenRecursion.java

Vì sao: mỗi lần gọi thêm một frame, và stack của thread có giới hạn. Heap còn trống bao nhiêu cũng không giúp được. Sửa: thêm trường hợp dừng, hoặc đổi thành vòng lặp. Tăng `-Xss` chỉ là dời chỗ hỏng.

## 2. Nhầm hai lỗi "không thấy class"

- `ClassNotFoundException`: code tìm class **bằng tên** lúc chạy (`Class.forName`) mà không có.
- `NoClassDefFoundError`: lúc biên dịch có, lúc chạy thiếu; hoặc khởi tạo từng thất bại như trên.

Sửa: xem classpath lúc chạy trước, rồi mới xem code.

## 3. Đặt việc nặng vào khối `static`

Mở kết nối cơ sở dữ liệu trong `static {}` thì lỗi mạng biến thành `NoClassDefFoundError` khó hiểu, và test nào đụng tới class cũng phải có cơ sở dữ liệu. Sửa: làm trong constructor hoặc phương thức khởi động rõ ràng.

## 4. "Java chậm vì chạy qua máy ảo"

Phương thức nóng được biên dịch thành mã máy, dựa trên cả số liệu lúc chạy. Cái giá thật nằm ở khởi động và lúc chưa nóng máy, đáng kể với chương trình chạy vài trăm mili giây.

# Tóm tắt

- Class được nạp khi cần, khởi tạo một lần ở lần dùng thật đầu tiên.
- Stack riêng từng thread, heap dùng chung.
- Java truyền theo giá trị; tham chiếu cũng là một giá trị.
- Bytecode chạy mọi nơi, JIT biến phần nóng thành mã máy.

Bài tiếp theo: `053-garbage-collection`, ai dọn các object trên heap.
=====QUIZ
# Quiz: Kiến trúc JVM

Trả lời mà không mở lại bài.

1. Nêu ba phần của JVM và việc của mỗi phần.
2. Nạp class khác khởi tạo class thế nào? Việc nào chạy khối `static`?
3. `static final String NAME = "shop"` được đọc từ class khác. Khối `static` có chạy không? Vì sao?
4. Phương thức nhận một `List`, gọi `list.add("x")` rồi `list = new ArrayList<>()`. Người gọi thấy gì?
5. Log có `NoClassDefFoundError: Could not initialize class Config`. Bạn tìm gì tiếp theo?
6. Viết trạng thái ngăn tính toán sau từng lệnh của `iload_0, iload_1, imul, iconst_5, iadd` với tham số 4 và 2.
7. `StackOverflowError` trong khi heap còn 90% trống. Giải thích.
8. Lần gọi đầu 46 micro giây, lần thứ 200 là 2 micro giây. Điều gì đã xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. Class loader: tìm và nạp class. Vùng nhớ: heap, stack, metaspace. Bộ thực thi: thông dịch và biên dịch JIT.
2. Nạp là đọc file `.class`. Khởi tạo là gán trường static và chạy khối `static`, xảy ra ở lần dùng thật đầu tiên.
3. Không. Giá trị đã được chép vào nơi dùng lúc biên dịch.
4. Thấy phần tử `"x"`. Phép gán chỉ đổi bản sao tham chiếu của phương thức.
5. Lần lỗi đầu tiên của class đó: `ExceptionInInitializerError` và nguyên nhân bên trong.
6. `4`; `4, 2`; `8`; `8, 5`; `13`.
7. Stack của thread có giới hạn riêng. Quá nhiều frame, thường do đệ quy không dừng.
8. JIT đã biên dịch phương thức nóng thành mã máy.

</details>
