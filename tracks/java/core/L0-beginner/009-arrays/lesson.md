---
title: "Mảng"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/008-loops
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, arrays
  - https://thinkjava.org/  # Think Java 2e, ch. 7 Arrays and References (pp. 107–122)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 7 arrays (pp. 257–270)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo mảng và khởi tạo giá trị.
2. Truy cập phần tử qua chỉ số (bắt đầu từ 0).
3. Duyệt mảng bằng vòng lặp `for` và `for-each`.
4. Sắp xếp mảng bằng `Arrays.sort` và sao chép mảng bằng `Arrays.copyOf`.

# Giải thích

Bài 008 đã học vòng lặp. Bài này chuyển đến **mảng** — cấu trúc lưu nhiều giá trị cùng kiểu trong một biến.

## 1. Khai báo mảng

```java
int[] numbers = {10, 20, 30, 40, 50};
```

**Lý do:** `int[]` là mảng số nguyên; `{...}` liệt kê các giá trị ban đầu.

## 2. Truy cập phần tử

Chỉ số bắt đầu từ 0. `numbers[0]` là phần tử đầu tiên, `numbers[4]` là phần tử cuối.

```java
System.out.println(numbers[0]);   // 10
System.out.println(numbers[4]);   // 50
```

**Quan trọng:** Chỉ số ngoài phạm vi (ví dụ `numbers[5]` với mảng 5 phần tử) gây `ArrayIndexOutOfBoundsException`.

## 3. Duyệt mảng

Dùng `for` với chỉ số, hoặc `for-each` đơn giản hơn.

```java
for (int x : numbers) {
    System.out.print(x + " ");
}
```

Kết quả:

```
10 20 30 40 50 
```

## 4. Sắp xếp và sao chép

```java
import java.util.Arrays;

int[] sorted = {30, 10, 50, 20, 40};
Arrays.sort(sorted);          // {10, 20, 30, 40, 50}
int[] copied = Arrays.copyOf(numbers, numbers.length);
```

`Arrays.sort` sắp xếp tại chỗ; `Arrays.copyOf` tạo mảng mới cùng giá trị.

# Ví dụ

## I Do — ví dụ mẫu: tìm giá trị lớn nhất trong mảng

```java
public class MaxArray {
    public static void main(String[] args) {
        int[] scores = {85, 72, 90, 68, 77};
        int max = scores[0];
        for (int i = 1; i < scores.length; i++) {
            if (scores[i] > max) {
                max = scores[i];
            }
        }
        System.out.println("Điểm cao nhất: " + max);
    }
}
```

**Lý do từng bước:**

- `max = scores[0]` gán giá trị đầu làm lớn nhất tạm thời.
- Duyệt từ phần tử thứ 2; nếu thấy lớn hơn `max` thì cập nhật.
- Sau khi duyệt xong, `max` là lớn nhất.

Dịch và chạy:

```
javac MaxArray.java
java MaxArray
```

Kết quả:

```
Điểm cao nhất: 90
```

## We Do — cùng làm: sắp xếp mảng

Sắp xếp `{30, 10, 50}` tăng dần rồi in ra `[10, 30, 50]`. Gợi ý: phương thức sắp xếp sửa ngay mảng cũ, không trả về mảng mới. Để in cả mảng, dùng `Arrays.toString(...)`: nó đổi mảng thành chữ dạng `[a, b, c]`.

Chép khung dưới đây vào `SortArray.java` trong một thư mục riêng, điền các chỗ `____`, rồi dịch và chạy.

```java
import java.util.Arrays;

public class SortArray {
    public static void main(String[] args) {
        int[] numbers = {30, 10, 50};
        ____;
        System.out.println(____);
    }
}
```

Đáp án (`code/SortArray.java`):

```java
import java.util.Arrays;

public class SortArray {
    public static void main(String[] args) {
        int[] numbers = {30, 10, 50};
        Arrays.sort(numbers);
        System.out.println(Arrays.toString(numbers));
    }
}
```

Kết quả:

```
[10, 30, 50]
```

In thẳng `System.out.println(numbers)` không ra nội dung mảng mà ra một chuỗi kiểu `[I@1b6d3586`, nên cần `Arrays.toString`.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `ArraySum.java`: tính tổng các phần tử mảng `{5, 10, 15, 20}`.
2. `CopyArray.java`: sao chép mảng `{1, 2, 3}` bằng `Arrays.copyOf`, in mảng sao chép.
3. `ReversePrint.java`: in mảng ngược lại bằng vòng lặp `for` (chỉ số giảm).
4. `SearchArray.java`: kiểm tra giá trị `7` có trong mảng `{1, 3, 7, 9}` không (in `true`/`false`).

# Lỗi hay gặp

- **Chỉ số mảng ngoài phạm vi.**
  - Sai: `numbers[5]` với mảng 5 phần tử (chỉ số 0–4).
  - Thông báo lỗi thực: `java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5`.
  - Vì sao: chỉ số hợp lệ là 0 đến `length - 1`.
  - Sửa: dùng chỉ số trong phạm vi, hoặc kiểm tra trước khi truy cập.

- **Quên khởi tạo mảng.**
  - Sai: `int[] numbers; System.out.println(numbers[0]);` (chưa gán `{...}`).
  - Thông báo lỗi thực: `error: variable numbers might not have been initialized`.
  - Vì sao: biến mảng phải được khởi tạo trước khi dùng.
  - Sửa: `int[] numbers = {1, 2, 3};`.

- **Sai kiểu phần tử khi duyệt `for-each`.**
  - Sai: `for (int t : names)` với `String[] names`.
  - Thông báo lỗi thực: `error: incompatible types: String cannot be converted to int`.
  - Vì sao: kiểu biến phải khớp kiểu phần tử mảng.
  - Sửa: `for (String name : names)`.

- **Người mới học nghĩ `Arrays.sort` trả về mảng mới.**
  - Sai: `int[] sorted = Arrays.sort(numbers);` hy vọng gán kết quả.
  - Thông báo lỗi thực: `error: incompatible types: void cannot be converted to int[]`.
  - Vì sao: `Arrays.sort` trả về `void`, sắp xếp tại chỗ.
  - Sửa: gọi `Arrays.sort(numbers);` rồi dùng `numbers`.

# Tóm tắt

- Mảng lưu nhiều giá trị cùng kiểu; chỉ số bắt đầu từ 0.
- Truy cập qua `numbers[index]`; độ dài là `numbers.length`.
- Duyệt bằng `for` hoặc `for-each`.
- `Arrays.sort` sắp xếp tại chỗ; `Arrays.copyOf` tạo bản sao.
- Chỉ số ngoài phạm vi gây `ArrayIndexOutOfBoundsException`.

Bài kế tiếp: `010-mini-project-calculator` — máy tính console đọc nhập từ người dùng.
