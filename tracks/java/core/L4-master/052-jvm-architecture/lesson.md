---
title: ""Kiến trúc JVM: từ file .class tới mã máy""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L0-beginner/002-hello-world
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/jvm-tutorial-java-virtual-machine-architecture-explained-for-beginners/
  - https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html  # runtime data areas
  - https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html  # loading, linking, initializing
video:
  youtube: null
  tiktok: null
---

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

`ClassLoading.java`:

```java
public class ClassLoading {
    static class Settings {
        static final String NAME = "shop";
        static final Object LOCK = new Object();

        static {
            System.out.println("  Settings is initialized");
        }
    }

    public static void main(String[] args) {
        System.out.println("read a compile-time constant: " + Settings.NAME);
        System.out.println("declare a variable");
        Settings settings;
        System.out.println("read a normal static field:");
        Object lock = Settings.LOCK;
        System.out.println("read it again: " + (lock == Settings.LOCK));

        System.out.println("String is loaded by " + String.class.getClassLoader());
        System.out.println("this class is loaded by " + ClassLoading.class.getClassLoader().getName());
        System.out.println("its parent is " + ClassLoading.class.getClassLoader().getParent().getName());
    }
}
```

```
read a compile-time constant: shop
declare a variable
read a normal static field:
  Settings is initialized
read it again: true
String is loaded by null
this class is loaded by app
its parent is platform
```

1. `NAME` là hằng số biết trước lúc biên dịch. `javac` chép thẳng chuỗi `"shop"` vào nơi dùng, nên `Settings` chưa được khởi tạo.
2. Khai báo biến `Settings settings` cũng chưa cần tới class.
3. Đọc `LOCK` mới là lần dùng thật đầu tiên. Khối `static` chạy, và chỉ chạy một lần.
4. Ba dòng cuối là chuỗi class loader: `bootstrap` (hiện ra là `null`) nạp `String`, `platform` ở giữa, `app` nạp code của bạn. Loader con hỏi loader cha trước, nên bạn không thể thay `java.lang.String` bằng bản của mình.

## Stack và heap

`StackAndHeap.java`:

```java
public class StackAndHeap {
    static class Cart {
        int items;
    }

    static void change(int count, Cart cart) {
        count = 99;
        cart.items = 99;
        cart = new Cart();
        cart.items = 1;
    }

    public static void main(String[] args) {
        int count = 2;
        Cart cart = new Cart();
        cart.items = 2;
        change(count, cart);
        System.out.println("count = " + count + ", cart.items = " + cart.items);
    }
}
```

```
count = 2, cart.items = 99
```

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

`BrokenInitializer.java`:

```java
public class BrokenInitializer {
    static class Config {
        static final int PORT = Integer.parseInt("eighty");
    }

    public static void main(String[] args) {
        try {
            System.out.println(Config.PORT);
        } catch (ExceptionInInitializerError error) {
            System.out.println("first time:  " + error.getCause());
        }
        System.out.println(Config.PORT);
    }
}
```

Dự đoán hai dòng: lần đầu đọc `PORT` lỗi gì? Lần thứ hai thì sao, có thử đọc lại `"eighty"` không?

```
first time:  java.lang.NumberFormatException: For input string: "eighty"
Exception in thread "main" java.lang.NoClassDefFoundError: Could not initialize class BrokenInitializer$Config
Caused by: java.lang.ExceptionInInitializerError: Exception java.lang.NumberFormatException: For input string: "eighty" [in thread "main"]
```

Khởi tạo chỉ được thử **một lần**. Lần đầu lỗi thật nằm trong `ExceptionInInitializerError`. Từ lần sau, class bị coi là hỏng và bạn thấy `NoClassDefFoundError: Could not initialize class`. Gặp thông báo này trong log, hãy tìm ngược lên lần lỗi **đầu tiên**; ở đây dòng `Caused by` cũng nhắc lại nó.

## Tự làm (You Do)

1. Thêm `static { System.out.println("..."); }` vào hai class cha con. Tạo object của class con. Khối nào chạy trước?
2. Viết phương thức có vòng `for`, đọc bytecode của nó. Lệnh nào quay ngược lên đầu vòng lặp?
3. Chạy `java -Xlog:class+load ClassLoading.java | wc -l`. Có bao nhiêu class được nạp cho một chương trình nhỏ?

Lời giải: (1) cha trước, con sau; (2) `goto` ở cuối vòng, còn `if_icmpge` để thoát; (3) vài trăm tới hơn một nghìn, tùy phiên bản và cách chạy.

# Lỗi hay gặp

## 1. Đệ quy không có điểm dừng

`BrokenRecursion.java`:

```java
public class BrokenRecursion {
    static int depth(int level) {
        return depth(level + 1) + 1;
    }

    public static void main(String[] args) {
        depth(0);
    }
}
```

```
Exception in thread "main" java.lang.StackOverflowError
```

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
